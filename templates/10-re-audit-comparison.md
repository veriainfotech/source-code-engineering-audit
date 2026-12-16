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

# Re-audit comparison

## Baseline

{{Baseline path, audit_id and commit, and the current commit. In an initial audit: "No comparison was performed: this is an initial audit."}}

## Transitions

| Finding ID | Priority | Re-audit status | Current evidence |
|---|---|---|---|
| {{ID}} | {{priority}} | {{status}} | {{path:line and what it shows}} |

## New findings

{{Findings with status NEW, or "None". In an initial audit: "Not applicable: this is an initial audit."}}

## Summary

{{Count per re-audit status. In an initial audit: "Not applicable: this is an initial audit."}}
