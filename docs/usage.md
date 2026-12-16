# Usage

Installation is described in the [README](../README.md#installation).

## Commands

Start Claude Code in the root of the project to audit, then type one of:

```text
/source-code-engineering-audit:architecture-audit lang=en
/source-code-engineering-audit:architecture-re-audit lang=en
/source-code-engineering-audit:full-audit lang=en
```

## Arguments

| Argument | Values | Default |
|---|---|---|
| `lang` | `en` (the only supported language) | `en` |
| `path` | directory relative to the working directory | whole repository |

Reports are written under `audit/report/<YYYY-MM-DD>/engineering/` in the Git root of the audited project, also when `path` is given.

## Headless use

```bash
claude -p "/source-code-engineering-audit:architecture-audit lang=en" \
  --permission-mode acceptEdits \
  --allowedTools "Bash(date *)" "Bash(mkdir *)" "Bash(mv *)" "Bash(ls *)" "Bash(git *)"
```

`acceptEdits` lets Claude create the report files without a prompt. It also auto-approves other edits in the working directory, so for unattended runs prefer a clean checkout.

## Reading a report

- Start with `01-executive-summary.md`, then the ledger in `05-findings.md` and the actions in `08-remediation-roadmap.md`.
- Read priority and confidence together. `HIGH` priority with `LOW` confidence means "serious if true; verify before planning work around it".
- Check `09-coverage-and-limitations.md` before treating the absence of a finding as evidence that nothing is wrong.
