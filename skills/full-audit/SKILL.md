---
name: full-audit
description: Runs every audit of the source-code-engineering-audit plugin in one command and writes English Markdown reports to audit/report/<date>/engineering/. Does not run any other plugin. Explicit invocation only.
argument-hint: "[lang=en] [path=<directory>]"
allowed-tools:
  - Read(/${CLAUDE_PLUGIN_ROOT}/references/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/templates/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json)
disable-model-invocation: true
disallowed-tools: Edit, NotebookEdit
---

# Full engineering audit

This skill only orchestrates. All audit logic and report rules live in the audit skills of this plugin.

Arguments: `$ARGUMENTS`

## Audits to run, in order

1. `${CLAUDE_PLUGIN_ROOT}/skills/architecture-audit/SKILL.md`

This list is the complete set of implemented audits. Do not invent or improvise an audit that is not listed. The re-audit is not part of it.

## Workflow

For each audit in the list, read its `SKILL.md` and carry it out to completion, with the arguments above, before starting the next. Do not ask for confirmation between audits. If one fails or declines, record the reason and continue with the remaining ones.

## Completion criteria

Every listed audit has either met its own completion criteria or is reported with the reason it did not. Finish with the delivery message defined in the unified standard, once per audit.
