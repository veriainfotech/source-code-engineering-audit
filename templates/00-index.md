---
audit_id: {{audit id}}
audit_type: {{engineering or security}}
audit_date: {{YYYY-MM-DD}}
project: {{project name}}
plugin: {{plugin name}}
plugin_version: {{plugin version}}
report_language: en
audit_status: {{completed, completed_with_limitations or incomplete}}
---

# Audit index

## Run

| Field | Value |
|---|---|
| Mode | {{initial or re-audit}} |
| Started at | {{ISO 8601 local timestamp with offset}} |
| Commit | {{sha, or "not a Git repository"; note a dirty working tree}} |
| Scope | {{whole repository, or the path= value}} |
| Report directory | {{repository-relative path}} |
| Baseline | {{"none", or repository-relative path of the baseline run}} |

## Summary

{{Two to five sentences: what was audited and the overall result.}}

## Reports

{{Numbered list with a relative link to every other file of this run, in file-name order.}}

## Handling

These reports quote source code and describe unresolved weaknesses. Review who can read them before committing or sharing this directory.
