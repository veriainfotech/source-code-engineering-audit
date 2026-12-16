# Reporting methodology

The output contract is defined in `${CLAUDE_PLUGIN_ROOT}/references/reporting/unified-audit-report-standard.md` and the layout of files `00` to `10` in `${CLAUDE_PLUGIN_ROOT}/templates/`. Both are binding. This file adds only what is specific to engineering audits.

## Category

Category `engineering`, `audit_type: engineering`, ID prefix `ENG` (`ENG-YYYYMMDD-NNN`).

## Specialist reports

A run writes 18 files: the 11 common files and these 7, each following `templates/specialist-report.md`.

| File | Content |
|---|---|
| `11-software-architecture-and-design.md` | Layer separation, module inventory, dependency direction, cycles or how their absence was checked, coupling, patterns, strengths |
| `12-code-quality-and-maintainability.md` | Code organization, implementation-level design, duplication, complexity, error handling, technical debt |
| `13-php-engineering.md` | PHP language and tooling practice, or `NOT_APPLICABLE` with evidence of absence |
| `14-nodejs-engineering.md` | Node.js/TypeScript backend practice, or `NOT_APPLICABLE` with evidence of absence |
| `15-framework-and-api-design.md` | Framework implementation against the loaded checklist, API and service design, database access architecture |
| `16-testing-and-reliability.md` | What the existing tests cover, established by reading them; failure handling, timeouts, retries, idempotency |
| `17-dependencies-and-components.md` | Declared and locked components, how they are used and isolated, maintenance risks evidenced in the repository |

## Domain content of the common files

- `04-architecture-and-data-flows.md`: an overall Mermaid diagram, a module dependency diagram with edge witnesses, and a sequence or flow diagram of a representative request. Solid edges (`-->`) are confirmed, dashed (`-.->`) are inferred; about 25 nodes per diagram at most.
- `06-standards-assessment.md`: design principles and patterns, conformance to any architecture the project declares, and coding standards it configures for itself.

## Domain details of a finding

Engineering findings have no `Domain details` subsection. Never add CVSS scores or vectors.
