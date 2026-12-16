---
name: architecture-re-audit
description: Read-only engineering re-audit of the current application's source code against its most recent engineering audit. Verifies fixes and regressions, looks for new findings, and writes English Markdown reports to audit/report/<date>/engineering/. Explicit invocation only.
argument-hint: "[lang=en] [path=<directory>]"
allowed-tools:
  - Read(/${CLAUDE_PLUGIN_ROOT}/references/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/templates/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json)
disable-model-invocation: true
disallowed-tools: Edit, NotebookEdit
---

# Engineering re-audit

You compare the current source code with a previous engineering audit produced by this plugin and write a new, complete set of reports. Previous reports are read-only.

Arguments: `$ARGUMENTS`

## Load the references

Read `${CLAUDE_PLUGIN_ROOT}/skills/architecture-audit/SKILL.md` and everything it lists under "Load the references". Its invariants, error handling and completion criteria apply unchanged to this skill. If any file cannot be read, stop and name it.

## Workflow

### Step 0: Arguments
Validate the arguments against "Arguments" in the unified standard. On an invalid argument, stop before creating anything.

### Step 1: Baseline
Resolve `ROOT`, then find the baseline as "Re-audit rules" in the unified standard defines, with category `engineering`. Also apply any rule for older baselines in `reporting-methodology.md`.

If there is no valid baseline, stop here. Explain that a re-audit needs a previous completed audit, list any rejected candidates with the reason, and suggest `/source-code-engineering-audit:architecture-audit`. Create nothing.

### Step 2: Report directory
Claim a new `REPORT_DIR` as "Output location" in the unified standard defines, with category `engineering`. If the baseline was in that directory, the claim has moved it into `runs/`: read it from there from now on, and name that path as the baseline in the reports and the delivery message.

### Step 3: Revalidate
Build the work list from the baseline ledger: every Finding ID, including ones already `FIXED`, which are the regression candidates. Re-read the current code for each and propose exactly one re-audit status with current evidence.

### Step 4: Look for new findings
Run Discovery and Analysis from the domain workflow over the whole current scope, not only changed files.

### Step 5: Validation
Follow "Validation" in the domain workflow, for new candidates and for the proposed re-audit statuses.

### Step 6: Standards assessment and rating
Follow "Standards assessment and rating" in the domain workflow.

### Step 7: Reports
Write the reports as Step 7 of the audit skill describes, with mode `re-audit`. Keep existing Finding IDs. `05-findings.md` carries the updated ledger including fixed findings, and `10-re-audit-comparison.md` contains the baseline and every transition with current evidence.

## Completion criteria

The completion criteria of the audit skill, and: every Finding ID in the baseline ledger has exactly one re-audit status in `10-re-audit-comparison.md`, and the contents of earlier reports are unchanged.
