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

# Architecture and data flows

## Overview

{{The system as implemented, with a Mermaid diagram of its components.}}

## Components and boundaries

{{Modules, layers or trust boundaries relevant to this audit, with evidence.}}

## Request and data flows

{{At least one representative flow, traced with path:line evidence. Asynchronous paths if present.}}

## External integrations

{{Databases, services and APIs the code talks to, or a statement that none were found and how that was checked.}}
