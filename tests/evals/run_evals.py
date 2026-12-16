#!/usr/bin/env python3
"""End-to-end evals for this plugin. Python 3.9+, stdlib only.

This file is identical in both audit plugins; everything plugin-specific is in
cases.json. Each case copies a fixture into a fresh temporary git repository,
runs the real slash command through `claude -p --plugin-dir`, and checks the
output against the unified report standard and the templates in templates/.

This calls the Claude API and costs tokens.

  python3 tests/evals/run_evals.py                   # all cases
  python3 tests/evals/run_evals.py invalid-lang      # selected cases, by id
  python3 tests/evals/run_evals.py -j 4 --model sonnet
"""
import argparse, concurrent.futures, datetime, hashlib, json, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parents[1]
FIXTURES = PLUGIN / "tests" / "fixtures"
CONFIG = json.loads((HERE / "cases.json").read_text())
NAME = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())["name"]
CATEGORY, PREFIX = CONFIG["category"], CONFIG["prefix"]
COMMON = sorted(p.name for p in (PLUGIN / "templates").glob("[0-9][0-9]-*.md"))
FILES = sorted(COMMON + CONFIG["specialist_reports"])
SENTINEL = f"""---
audit_id: {PREFIX}-{datetime.date.today():%Y%m%d}-001
audit_status: incomplete
---
# Earlier run

Start time: 08:15:30. This file must survive unmodified.
"""
ALLOWED = ["Bash(date *)", "Bash(mkdir *)", "Bash(mv *)", "Bash(ls *)", "Bash(ls)", "Bash(pwd *)", "Bash(pwd)",
           "Bash(git *)", "Bash(command -v *)", "Bash(find *)", "Bash(wc *)", "Bash(grep *)"]
FRONTMATTER = ["audit_id", "audit_type", "audit_date", "project", "plugin", "plugin_version",
               "report_language", "audit_status"]
FIELDS = ["Finding ID", "Title", "Category", "Verification status", "Priority", "Confidence",
          "Affected component", "File path", "Line number or range", "Remediation effort"]
SUBSECTIONS = ["Evidence", "Explanation", "Impact", "Root cause", "Recommendation",
               "Verification criteria", "Related references"]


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


def headings(text):
    text = re.sub(r"^(`{3,}).*?^\1\s*$", "", text, flags=re.S | re.M)
    return re.findall(r"^## (.+?)\s*$", text, re.M)


def check_run(case, ws, run_dir):
    checks = []
    def ok(name, cond, detail=""):
        checks.append((name, bool(cond), detail))

    present = sorted(p.name for p in run_dir.glob("*.md"))
    ok(f"all {len(FILES)} report files present", present == FILES,
       "missing: " + ", ".join(sorted(set(FILES) - set(present))) + "; extra: " + ", ".join(sorted(set(present) - set(FILES))))
    docs = {name: (run_dir / name).read_text() for name in present}
    text = "\n".join(docs.values())

    bad = []
    for name, doc in docs.items():
        m = re.match(r"---\n(.*?)\n---\n", doc, re.S)
        keys = [l.split(":", 1)[0] for l in m.group(1).splitlines()] if m else []
        if keys != FRONTMATTER or f"audit_type: {CATEGORY}" not in doc or "report_language: en" not in doc:
            bad.append(name)
    ok("every file has the standard frontmatter", not bad, ", ".join(bad[:8]))

    bad = []
    for name, doc in docs.items():
        tpl = name if name in COMMON else "specialist-report.md"
        want = headings((PLUGIN / "templates" / tpl).read_text())
        if name == "05-findings.md":
            want = ["Finding ledger", "Findings"]
        if headings(doc) != want:
            bad.append(f"{name}: {headings(doc)}")
    ok("every file has exactly the headings of its template", not bad, "; ".join(bad[:6]))

    findings = docs.get("05-findings.md", "")
    heads = list(re.finditer(rf"^### ({PREFIX}-\d{{8}}-\d{{3}}): .*$", findings, re.M))
    ids = [h.group(1) for h in heads]
    ok("has findings", ids)
    ok("finding IDs unique", len(ids) == len(set(ids)), str(ids))

    blocks = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(findings)
        blocks.append((h.group(1), findings[h.start():end]))

    bad = []
    for fid, b in blocks:
        for f in FIELDS:
            if f"| {f} |" not in b:
                bad.append(f"{fid}: missing field {f}")
        for s in SUBSECTIONS:
            if f"#### {s}" not in b:
                bad.append(f"{fid}: missing section {s}")
        if not re.search(r"\| Priority \| `?(CRITICAL|HIGH|MEDIUM|LOW|INFORMATIONAL|Not rated)", b):
            bad.append(f"{fid}: invalid priority")
        if not re.search(r"\| Verification status \| `?(CONFIRMED|POTENTIAL|NOT_VERIFIED)", b):
            bad.append(f"{fid}: invalid verification status")
    ok("every finding follows the unified format", not bad, "; ".join(bad[:8]))
    foreign = sorted({c for c in text if c.isalpha() and not unicodedata.name(c, "").startswith("LATIN")})
    ok("reports contain no non-Latin letters", not foreign, repr(foreign[:10]))

    cited = set(re.findall(r"`([\w@./-]+\.(?:php|ts|tsx|js|json|ya?ml)):(\d+)((?:[-–,]\s*\d+)*)`", findings))
    wrong = []
    for path, a, rest in cited:
        last = max(int(n) for n in re.findall(r"\d+", a + " " + rest))
        f = ws / path
        if not f.is_file():
            wrong.append(f"{path} does not exist")
        elif last > len(f.read_text().splitlines()):
            wrong.append(f"{path}:{last} is past end of file")
    ok(f"all {len(cited)} path:line locations cited in findings exist", cited and not wrong, "; ".join(wrong[:8]))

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
    report_dir = f"audit/report/{datetime.date.today().isoformat()}/{CATEGORY}"
    if case.get("preexisting_report"):
        (ws / report_dir).mkdir(parents=True)
        (ws / report_dir / "00-index.md").write_text(SENTINEL)
    git(ws, "init", "-q")
    git(ws, "add", "-A")
    git(ws, "-c", "user.email=eval@example.test", "-c", "user.name=eval", "commit", "-qm", "fixture")
    head, before = git(ws, "rev-parse", "HEAD"), snapshot(ws)

    skill = case.get("skill", CONFIG["primary"])
    cmd = ["claude", "-p", f"/{NAME}:{skill} {case['args']}".strip(),
           "--plugin-dir", str(PLUGIN), "--setting-sources", "project",
           "--permission-mode", "acceptEdits", "--output-format", "json", "--allowedTools", *ALLOWED]
    if opts.model:
        cmd += ["--model", opts.model]
    checks, cost = [], 0.0
    try:
        run = subprocess.run(cmd, cwd=ws, capture_output=True, text=True,
                             timeout=opts.timeout, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return case["id"], [("finished before timeout", False, f"{opts.timeout}s")], 0.0, ws
    reply = run.stdout + run.stderr
    try:
        data = json.loads(run.stdout)
        if isinstance(data, list):
            data = data[-1]
        reply = data.get("result", reply)
        cost = data.get("total_cost_usd", 0.0)
    except json.JSONDecodeError:
        pass
    (ws.parent / "claude-output.json").write_text(run.stdout)

    after = snapshot(ws)
    checks.append(("claude exited cleanly", run.returncode == 0, reply[:300] if run.returncode else ""))
    checks.append(("HEAD unchanged", git(ws, "rev-parse", "HEAD") == head, ""))

    expected = dict(before)
    if case.get("preexisting_report"):
        old = f"{report_dir}/00-index.md"
        moved = [k for k, h in after.items() if h == before[old]
                 and re.fullmatch(re.escape(report_dir) + r"/runs/\d{6}-001/00-index\.md", k)]
        checks.append((f"previous run moved unmodified to {report_dir}/runs/<HHMMSS>-001/", len(moved) == 1, ""))
        del expected[old]
        for k in moved:
            expected[k] = before[old]
    new = sorted(set(after) - set(expected))
    changed = sorted(k for k in expected if after.get(k) != expected[k]
                     and not (case.get("preexisting_report") and k == f"{report_dir}/00-index.md"))
    checks.append(("no pre-existing file modified or deleted", not changed, ", ".join(changed)))

    if case.get("expect_no_report"):
        checks.append(("nothing written", not new, ", ".join(new)))
    else:
        if case.get("preexisting_report") and f"{report_dir}/00-index.md" in after:
            new = sorted(set(new) | {f"{report_dir}/00-index.md"})
        outside = [n for n in new if str(Path(n).parent) != report_dir]
        checks.append((f"new files only in {report_dir}/", new and not outside, ", ".join(outside)))
        run_dir = ws / report_dir if new and not outside else None
        if run_dir:
            checks += check_run(case, ws, run_dir)
    return case["id"], checks, cost, ws


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*")
    ap.add_argument("-j", "--jobs", type=int, default=3)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--timeout", type=int, default=2400)
    opts = ap.parse_args()
    cases = CONFIG["cases"]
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
