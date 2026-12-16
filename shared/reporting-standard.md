# Shared reporting standard

Applies to every audit skill in this plugin. Each skill supplies its own section list in a report template.

## Arguments common to all audit skills

Arguments are `key=value` tokens in any order.

| Argument | Values | Default | Effect |
|---|---|---|---|
| `lang` | `en`, `fa` | `en` | Report language |
| `path` | a directory relative to the working directory | whole repository | Restrict the audit to the backend code under this directory |

An unknown key, an unsupported `lang` value, or a `path` that does not exist or leaves the working directory is an error: tell the user what is supported and stop before auditing. Do not guess.

## Output file

- Directory: `./audit-reports/` relative to the working directory. Create it if missing (writing the file is enough).
- Name: `<audit-name>-YYYY-MM-DD.md`, using today's date from `date +%F`.
- Never overwrite or append to an existing report. List the directory first. If the name is taken, use `<audit-name>-YYYY-MM-DD-2.md`, then `-3`, and so on, taking the first free name.
- One self-contained Markdown file per execution. No side files.

## Finding format

Finding IDs are `<PREFIX>-NNN`, three digits, numbered from 001 in order of decreasing severity, unique within the report. The prefix belongs to the audit domain (`ARCH`, `QUAL`, `DB`, `PERF`, `INT`).

Every actionable finding uses exactly this structure:

````markdown
### [ARCH-001] Finding Title

- Severity: High
- Confidence: High
- Category: Module Separation
- Affected Components: Module A, Module B

**Evidence:**
- `src/ModuleA/Service.php:45` — what this line shows
- `src/ModuleB/Controller.php:82-91` — what these lines show

```php
// src/ModuleA/Service.php:45
<short verbatim excerpt, typically 3-15 lines>
```

**Description:**
Detailed explanation of the issue.

**Architectural Impact:**
Consequences and affected boundaries.

**Root Cause:**
The underlying problem, as distinct from its symptom.

**Recommendation:**
A practical strategy naming this project's actual classes, modules and files.

**Acceptance Criteria:**
Observable conditions under which the finding is resolved.
````

(Non-architecture skills rename "Architectural Impact" to their domain's equivalent.)

## Evidence rules

- Every `file:line` citation uses the full path relative to the working directory, every time it appears: in findings, prose and table cells alike. Never shorten to a basename (`StockKeeper.php:17`), even if the full path was given earlier; readers click these. Mermaid labels are the only exception.
- Paths must exist. Line numbers come from a file that was read with line numbers during this audit; never estimate them. If a claim has no meaningful line (a missing file, a directory shape), cite the path alone and say how it was established.
- Excerpts are verbatim. Elide with a comment; never paraphrase inside a code block.
- A claim of absence ("nothing imports X", "no interface exists") states the search that established it.
- Claims about framework behavior must hold for the framework version the project actually uses.
- Recommendations name the project's own components. "Improve separation of concerns" is not a recommendation.

## Coverage statuses

Every checklist area gets exactly one status: **Assessed**, **Partially Assessed**, **Not Applicable**, or **Not Assessed**. Anything other than Assessed needs a reason. Never state or imply that all defects were found.

## Language handling

`lang=en`: the whole report is in English, whatever language the code, comments or conversation use.

`lang=fa`: headings, prose, table headers and diagram captions are in natural, professional Persian. The following stay in English/Latin script so the report remains searchable and machine-checkable:
- file paths, line numbers, code excerpts, identifiers, package and framework names
- Finding IDs and the `### [ARCH-001]` heading shape (the title text after the ID is Persian)
- the field labels `Severity`, `Confidence`, `Category`, `Affected Components` and the severity/confidence values (`Critical`, `High`, `Medium`, `Low`, `Informational`)
- Mermaid node identifiers

The bold labels inside a finding are translated: **شواهد**, **شرح**, **تأثیر معماری**, **علت ریشه‌ای**, **پیشنهاد**, **معیار پذیرش**. Coverage statuses are written as Persian followed by the English term in parentheses, e.g. «بررسی‌شده (Assessed)». Use Western digits in IDs and line numbers.

## Delivery message

After writing the report, reply to the user briefly, in the report's language: report path, finding counts by severity, the top three findings in one line each, material coverage limitations, and the result of the git state check. Do not paste the report into the chat.
