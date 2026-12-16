#!/usr/bin/env python3
"""Checks that this plugin has the standard layout shared by both audit plugins.

Identical in both plugins. Python 3.9+, stdlib only, offline.
Usage: python3 tests/check_structure.py
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []

def need(rel):
    p = ROOT / rel
    if not p.is_file() or p.stat().st_size == 0:
        errors.append(f"missing or empty: {rel}")

REQUIRED = """
.claude-plugin/plugin.json
.claude-plugin/marketplace.json
.gitignore
README.md
agents/findings-validator.md
docs/architecture.md
docs/usage.md
references/methodology/audit-methodology.md
references/methodology/audit-scope.md
references/methodology/evidence-validation.md
references/methodology/reporting-methodology.md
references/methodology/risk-assessment.md
references/reporting/unified-audit-report-standard.md
references/standards/standards-catalog.md
references/frameworks/php-frameworks.md
references/frameworks/javascript-frameworks.md
templates/00-index.md
templates/01-executive-summary.md
templates/02-scope-and-methodology.md
templates/03-repository-inventory.md
templates/04-architecture-and-data-flows.md
templates/05-findings.md
templates/06-standards-assessment.md
templates/07-evidence-and-validation.md
templates/08-remediation-roadmap.md
templates/09-coverage-and-limitations.md
templates/10-re-audit-comparison.md
templates/specialist-report.md
tests/check_english_only.py
tests/check_structure.py
tests/evaluation-scenarios.md
tests/expected-behavior.md
tests/plugin-validation.md
tests/evals/run_evals.py
tests/evals/cases.json
""".split()
for rel in REQUIRED:
    need(rel)

config = json.loads((ROOT / "tests/evals/cases.json").read_text())
plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
category, primary = config["category"], config["primary"]
expected_skills = sorted([primary, primary.replace("-audit", "-re-audit"), "full-audit"])
skills = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
if skills != expected_skills:
    errors.append(f"skills are {skills}, expected {expected_skills}")
for s in skills:
    files = sorted(p.name for p in (ROOT / "skills" / s).iterdir() if p.name != ".DS_Store")
    if files != ["SKILL.md"]:
        errors.append(f"skills/{s} should contain only SKILL.md, has {files}")

if plugin["name"] != f"source-code-{category}-audit":
    errors.append("plugin name does not match the category")
if market["name"] != f"veria-{category}" or market["plugins"][0]["name"] != plugin["name"]:
    errors.append("marketplace identity does not match the plugin")
if list(plugin) != ["name", "displayName", "version", "description", "author", "keywords"]:
    errors.append(f"plugin.json keys differ from the standard: {list(plugin)}")

for p in (ROOT / "agents").glob("*.md"):
    m = re.match(r"---\n(.*?)\n---\n", p.read_text(), re.S)
    keys = re.findall(r"^(\w[\w-]*):", m.group(1), re.M) if m else []
    if keys != ["name", "description", "tools", "omitClaudeMd"]:
        errors.append(f"agents/{p.name}: frontmatter keys are {keys}")
    if not re.search(r"^tools: Read, Grep, Glob$", p.read_text(), re.M):
        errors.append(f"agents/{p.name}: tools must be exactly Read, Grep, Glob")

for folder in ("skills", "agents", "references"):
    for p in (ROOT / folder).rglob("*.md"):
        for ref in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([A-Za-z0-9._/-]+\.md)", p.read_text()):
            if not (ROOT / ref).is_file():
                errors.append(f"{p.relative_to(ROOT)}: broken reference {ref}")

for e in errors:
    print("FAIL", e)
print("structure OK" if not errors else f"{len(errors)} problem(s)")
sys.exit(1 if errors else 0)
