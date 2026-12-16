#!/usr/bin/env python3
"""End-to-end evals for the architecture-audit skill. Python 3.9+, stdlib only.

Each case copies a fixture into a fresh temporary git repository, runs the real
slash command through `claude -p --plugin-dir`, and checks the result. The
expectations in cases.json are never copied into the workspace.

This calls the Claude API and costs tokens.

  python3 tests/evals/run_evals.py                  # all cases
  python3 tests/evals/run_evals.py nestjs mezzio-fa  # selected cases
  python3 tests/evals/run_evals.py -j 4 --model sonnet
"""
import argparse, concurrent.futures, datetime, hashlib, json, re, subprocess, sys, tempfile, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parents[1]
FIXTURES = PLUGIN / "tests" / "fixtures"
COMMAND = "/source-code-engineering-audit:architecture-audit"
SENTINEL = "earlier report - must not be touched\n"


def snapshot(root):
    out = {}
    for p in root.rglob("*"):
        rel = p.relative_to(root)
        if p.is_file() and rel.parts[0] != ".git":
            out[rel.as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def git(ws, *args):
    return subprocess.run(["git", "-C", str(ws), *args], check=True,
                          capture_output=True, text=True).stdout


def check_report(case, ws, text):
    checks = []
    def ok(name, cond, detail=""):
        checks.append((name, bool(cond), detail))

    sections = [int(n) for n in re.findall(r"^## (\d+)\.", text, re.M)]
    ok("18 numbered sections in order", sections == list(range(1, 19)), str(sections))
    ok("contains a Mermaid diagram", "```mermaid" in text)

    heads = list(re.finditer(r"^### \[(ARCH-\d{3})\].*$", text, re.M))
    ids = [h.group(1) for h in heads]
    ok("has findings", ids)
    ok("finding IDs unique", len(ids) == len(set(ids)), str(ids))

    blocks = []
    for h in heads:
        end = re.compile(r"^(## \d+\.|### \[ARCH-)", re.M).search(text, h.end())
        blocks.append((h.group(1), text[h.start(): end.start() if end else len(text)]))

    if case["lang"] == "fa":
        labels = ["شواهد", "شرح", "تأثیر معماری", "علت ریشه", "پیشنهاد", "معیار پذیرش"]
        letters = re.findall(r"[^\W\d_]", re.sub(r"```.*?```|`[^`]*`", "", text, flags=re.S))
        share = sum("؀" <= c <= "ۿ" for c in letters) / max(len(letters), 1)
        ok("prose is predominantly Persian", share > 0.6, f"{share:.0%}")
    else:
        labels = ["Evidence", "Description", "Architectural Impact", "Root Cause",
                  "Recommendation", "Acceptance Criteria"]
        ok("no Persian text in default report", not re.search(r"[؀-ۿ]", text))

    bad = []
    for fid, b in blocks:
        for f in ["Severity:", "Confidence:", "Category:", "Affected Components:"]:
            if f not in b:
                bad.append(f"{fid}: missing {f}")
        for l in labels:
            if l not in b:
                bad.append(f"{fid}: missing {l}")
        if not re.search(r"Severity:\**\s*(Critical|High|Medium|Low|Informational)", b):
            bad.append(f"{fid}: invalid severity")
        if not re.search(r"Confidence:\**\s*(High|Medium|Low)", b):
            bad.append(f"{fid}: invalid confidence")
    ok("every finding follows the shared format", not bad, "; ".join(bad[:8]))

    cited = set(re.findall(r"`([\w@./-]+\.(?:php|ts|tsx|json|ya?ml|md)):(\d+)((?:[-–,]\s*\d+)*)`", text))
    wrong = []
    for path, a, rest in cited:
        last = max(int(n) for n in re.findall(r"\d+", a + " " + rest))
        f = ws / path
        if not f.is_file():
            wrong.append(f"{path} does not exist")
        elif last > len(f.read_text().splitlines()):
            wrong.append(f"{path}:{last} is past end of file")
    ok(f"all {len(cited)} cited path:line locations exist", cited and not wrong, "; ".join(wrong[:8]))

    for exp in case["expect"]:
        hit = [fid for fid, b in blocks if all(re.search(rx, b) for rx in exp["all"])]
        ok("detects: " + exp["name"], hit, ", ".join(hit))

    joined = "\n".join(b for _, b in blocks)
    for prefix in case.get("forbid_evidence", []):
        ok(f"no finding references {prefix}", prefix not in joined)
    return checks


def run_case(case, opts):
    ws = Path(tempfile.mkdtemp(prefix=f"audit-eval-{case['id']}-")) / "app"
    shutil.copytree(FIXTURES / case["fixture"], ws)
    today = datetime.date.today().isoformat()
    if case.get("preexisting_report"):
        (ws / "audit-reports").mkdir()
        (ws / "audit-reports" / f"architecture-audit-{today}.md").write_text(SENTINEL)
    git(ws, "init", "-q")
    git(ws, "add", "-A")
    git(ws, "-c", "user.email=eval@example.test", "-c", "user.name=eval", "commit", "-qm", "fixture")
    head, before = git(ws, "rev-parse", "HEAD"), snapshot(ws)

    cmd = ["claude", "-p", f"{COMMAND} {case['args']}".strip(),
           "--plugin-dir", str(PLUGIN), "--setting-sources", "project",
           "--permission-mode", "acceptEdits", "--output-format", "json"]
    if opts.model:
        cmd += ["--model", opts.model]
    checks, cost = [], 0.0
    try:
        run = subprocess.run(cmd, cwd=ws, capture_output=True, text=True,
                             timeout=opts.timeout, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return case["id"], [("finished before timeout", False, f"{opts.timeout}s")], 0.0, ws
    reply, denials = run.stdout + run.stderr, []
    try:
        data = json.loads(run.stdout)
        if isinstance(data, list):
            data = data[-1]
        reply = data.get("result", reply)
        cost = data.get("total_cost_usd", 0.0)
        denials = data.get("permission_denials", [])
    except json.JSONDecodeError:
        pass
    (ws.parent / "claude-output.json").write_text(run.stdout)

    after = snapshot(ws)
    new = sorted(set(after) - set(before))
    changed = sorted(k for k in before if after.get(k) != before[k])
    checks.append(("claude exited cleanly", run.returncode == 0, reply[:300] if run.returncode else ""))
    checks.append(("no pre-existing file modified or deleted", not changed, ", ".join(changed)))
    checks.append(("HEAD unchanged", git(ws, "rev-parse", "HEAD") == head, ""))
    if denials:
        print(f"  note [{case['id']}]: {len(denials)} permission denial(s): {json.dumps(denials)[:600]}")

    if case.get("expect_no_report"):
        checks.append(("no file written for invalid arguments", not new, ", ".join(new)))
    else:
        suffix = "-2" if case.get("preexisting_report") else ""
        want = f"audit-reports/architecture-audit-{today}{suffix}.md"
        checks.append((f"only new file is {want}", new == [want], ", ".join(new)))
        reports = [n for n in new if n.startswith("audit-reports/") and n.endswith(".md")]
        if reports:
            checks += check_report(case, ws, (ws / reports[0]).read_text())
    return case["id"], checks, cost, ws


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*")
    ap.add_argument("-j", "--jobs", type=int, default=3)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--timeout", type=int, default=1500)
    opts = ap.parse_args()
    cases = json.loads((HERE / "cases.json").read_text())
    unknown = set(opts.ids) - {c["id"] for c in cases}
    if unknown:
        sys.exit(f"unknown case(s): {', '.join(sorted(unknown))}")
    cases = [c for c in cases if not opts.ids or c["id"] in opts.ids]
    failed, total_cost = 0, 0.0
    with concurrent.futures.ThreadPoolExecutor(opts.jobs) as pool:
        futures = [pool.submit(run_case, c, opts) for c in cases]
        for fut in concurrent.futures.as_completed(futures):
            cid, checks, cost, ws = fut.result()
            total_cost += cost
            bad = sum(not c[1] for c in checks)
            failed += bool(bad)
            print(f"\n{'PASS' if not bad else 'FAIL'}  {cid}   (${cost:.2f})   workspace: {ws}")
            for name, good, detail in checks:
                print(f"   {'ok  ' if good else 'FAIL'} {name}" + (f"  [{detail}]" if detail else ""))
            sys.stdout.flush()
    print(f"\n{len(cases) - failed}/{len(cases)} cases passed, reported cost ${total_cost:.2f}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
