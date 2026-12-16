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

# Findings

## Finding ledger

| Finding ID | Title | Category | Priority | Verification status | Re-audit status | Fingerprint | First seen |
|---|---|---|---|---|---|---|---|
| {{ID}} | {{title}} | {{category}} | {{priority}} | {{verification status}} | {{re-audit status}} | {{root cause key \| primary path \| symbol}} | {{YYYY-MM-DD}} |

## Findings

{{Repeat the block below for each finding, ordered by priority and then ID. If there are none, say so.}}

<a id="{{finding id in lower case}}"></a>

### {{Finding ID}}: {{Title}}

| Field | Value |
|---|---|
| Finding ID | {{ID}} |
| Title | {{title}} |
| Category | {{category}} |
| Verification status | {{CONFIRMED / POTENTIAL / NOT_VERIFIED}} |
| Priority | {{CRITICAL / HIGH / MEDIUM / LOW / INFORMATIONAL / Not rated}} |
| Confidence | {{HIGH / MEDIUM / LOW}} |
| Affected component | {{module, service, class or route}} |
| File path | {{repository-relative path}} |
| Line number or range | {{line or start-end}} |
| Remediation effort | {{S / M / L, or "Not estimated" with the reason}} |

#### Evidence

- `{{path:line}}`: {{what this line shows; list further instances}}

```{{language}}
{{shortest verbatim excerpt that shows the problem, secrets redacted}}
```

#### Explanation

{{explanation}}

#### Impact

{{impact}}

#### Root cause

{{root cause}}

#### Recommendation

{{recommendation specific to this code}}

#### Verification criteria

{{observable conditions under which the finding is resolved}}

#### Related references

{{related Finding IDs, standards or links, or "None"}}

{{Only if this plugin's reporting-methodology.md defines domain details, add "#### Domain details" here with that content.}}
