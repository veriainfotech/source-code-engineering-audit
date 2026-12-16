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

# Coverage and limitations

## Coverage by area

| Area | Status | Evidence of coverage | Finding IDs | Notes |
|---|---|---|---|---|
| {{area from the methodology}} | {{ASSESSED / PARTIALLY_ASSESSED / NOT_ASSESSED / NOT_APPLICABLE}} | {{what was examined}} | {{IDs or "None"}} | {{reason for anything less than ASSESSED}} |

## Coverage by module

| Module or path | Status | How it was examined |
|---|---|---|
| {{path}} | {{status}} | {{read fully / sampled / searched}} |

## Limitations

{{Limits of static analysis for this project, insufficient evidence, assumptions about unaudited components.}}

## Observed outside this audit's scope

{{One line per observation with its location and no Finding ID, or "None".}}
