# Usage

## Running an audit

Start Claude Code in the root of the backend (or monorepo) to audit, with the plugin installed or loaded through `--plugin-dir`, then run:

```text
/source-code-engineering-audit:architecture-audit
```

## Arguments

| Argument | Values | Default |
|---|---|---|
| `lang` | `en`, `fa` | `en` |
| `path` | directory relative to the working directory | whole repository |

The report is always written to `./audit-reports/` under the working directory, also when `path` is given.

With `lang=fa`, prose and headings are Persian. File paths, code, Finding IDs, severity/confidence values and field labels stay in Latin script.

## Headless use

```bash
claude -p "/source-code-engineering-audit:architecture-audit path=apps/api" \
  --plugin-dir /path/to/source-code-engineering-audit \
  --permission-mode acceptEdits
```

`acceptEdits` lets Claude write the report file without a prompt. It also auto-approves other edits in the working directory, so for unattended runs prefer a clean checkout.

## Reading a report

- Start with Section 1, then Section 14 for the finding table and Section 16 for what to do first.
- Read severity and confidence together. `High` severity with `Low` confidence means "serious if true; verify before planning work around it".
- Check Section 18 before treating the absence of a finding as evidence of health. `Partially Assessed` and `Not Assessed` areas were not fully examined.

## Tips

- On a large monolith, audit one area at a time with `path=` for deeper coverage. A whole-repository run on a big codebase samples files and says so in Section 18.
- Commit or note local changes first. The audit reports pre-existing changes separately, but a clean tree makes the before/after check obvious.
- Reports quote source code. Decide whether `audit-reports/` should be committed or gitignored in the audited project; the plugin does not change `.gitignore`.
