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

# Repository inventory

## Technology stack

| Component | Detected value | Evidence |
|---|---|---|
| {{component}} | {{value}} | {{path:line}} |

## Structure and modules

{{Annotated tree and size per module.}}

## Entry points

{{HTTP, CLI, workers, scheduled jobs, consumers, each with evidence.}}

## Manifests and dependencies

{{Every manifest and lockfile, with declared and locked versions where known.}}
