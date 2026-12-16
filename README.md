# source-code-engineering-audit

A Claude Code plugin for evidence-based, read-only engineering audits of **backend** source code.

It reconstructs how an application is actually built (from code, wiring and configuration, not from what its documentation says), evaluates that architecture, and writes a single Markdown report with findings tied to real files and line numbers.

**Status:** v0.1.0. The **architecture audit** is implemented and tested. Four further audit domains are [planned](docs/development-roadmap.md) and have no commands yet.

## Supported technologies

| Stack | Support |
|---|---|
| PHP + Laminas MVC | Framework-specific checklist |
| PHP + Mezzio | Framework-specific checklist |
| Node.js / TypeScript + NestJS | Framework-specific checklist |
| Other PHP or Node.js backends | Generic architecture methodology only; not covered by the eval suite |
| Other languages | Not supported; the audit declines |

## Backend-only scope

Controllers, handlers, middleware, services, data access, workers, DI wiring and backend configuration are audited. React/Vue/Angular code, client-side JavaScript, HTML/CSS and UI/UX are not. In a monorepo, the audit identifies the backend boundary first and lists what it excluded. Details: [shared/backend-scope.md](shared/backend-scope.md).

## Installation

Requires Claude Code with plugin support (developed and tested on 2.1.348).

**From a local clone**, inside Claude Code:

```text
/plugin marketplace add /absolute/path/to/source-code-engineering-audit
/plugin install source-code-engineering-audit@voltan-engineering
```

or from a shell:

```bash
claude plugin marketplace add /absolute/path/to/source-code-engineering-audit
claude plugin install source-code-engineering-audit@voltan-engineering
```

**From GitHub**, once this repository is pushed and you have access to it:

```text
/plugin marketplace add veriainfotech/source-code-engineering-audit
/plugin install source-code-engineering-audit@voltan-engineering
```

## Load and test locally (no installation)

```bash
cd /path/to/the/backend/you/want/to/audit
claude --plugin-dir /absolute/path/to/source-code-engineering-audit
```

The plugin directory and the audited application are separate; do not copy the plugin into the application. After editing plugin files, run `/reload-plugins`.

## Commands

| Command | Result |
|---|---|
| `/source-code-engineering-audit:architecture-audit` | Architecture audit, English report |
| `/source-code-engineering-audit:architecture-audit lang=fa` | Architecture audit, Persian report |
| `/source-code-engineering-audit:architecture-audit path=apps/api` | Audit only the backend under `apps/api` |
| `/source-code-engineering-audit:architecture-audit lang=fa path=apps/api` | Arguments combine, in any order |

`lang` accepts `en` (default) or `fa`. Invalid arguments are rejected before the audit starts. More in [docs/usage.md](docs/usage.md).

## Report output

```text
./audit-reports/architecture-audit-YYYY-MM-DD.md
./audit-reports/architecture-audit-YYYY-MM-DD-2.md   # second run on the same day
```

One self-contained file per run, in the directory you run Claude Code from. Existing reports are never overwritten. Each report has 18 sections, from executive summary through findings, roadmap and an explicit coverage table.

## Methodology

1. **Repository discovery** — stack, versions, backend boundary, entry points
2. **Architectural inventory** — modules, routes, pipeline, services, contracts, DI wiring
3. **Relationship analysis** — dependency graph from imports *and* container wiring, including indirect cycles
4. **Architectural evaluation** — against the project's own objectives and framework conventions
5. **Findings verification** — every candidate is re-checked against source, with an attempt to refute it
6. **Completeness review** — every module and coverage area is accounted for or marked as not assessed

Severity (Critical → Informational) and confidence (High / Medium / Low) are assigned independently.

## Read-only policy

The audit is instructed not to edit code, install packages, run migrations, tests or application scripts, or change git state. Its only output is the report, and it compares `git status` before and after. This is enforced by the skill's instructions plus removal of the `Edit` tool while the skill runs; it is **not an OS-level sandbox**. Keep your normal Claude Code permission mode on for repositories you care about.

## Tests

```bash
claude plugin validate . --strict
python3 tests/evals/run_evals.py          # end-to-end; calls the Claude API, about $3 on Sonnet
```

The eval suite runs the real command against five fixture applications and checks detection of planted defects, report structure, citation validity, frontend exclusion, Persian output, argument handling, no-overwrite behavior and that no fixture file was modified. See [tests/evals/cases.json](tests/evals/cases.json).

## Roadmap

| ID | Skill | Status |
|---|---|---|
| 01 | `architecture-audit` | Implemented and tested |
| 02 | `code-quality-audit` | Planned |
| 03 | `database-audit` | Planned |
| 04 | `performance-audit` | Planned |
| 05 | `integration-audit` | Planned |
| — | `full-audit` (orchestrates 01–05) | Planned, after 01–05 |

See [docs/development-roadmap.md](docs/development-roadmap.md).
