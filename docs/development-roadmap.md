# Development roadmap

Only `architecture-audit` is implemented. Everything below is design requirements for future work. A skill directory is added under `skills/` only when that skill is implemented and has passing evals, because every directory there becomes a live command.

## Common requirements

Every domain skill:

- is independently invocable as `/source-code-engineering-audit:<name>` and produces its own `./audit-reports/<name>-YYYY-MM-DD.md`
- loads all four files in `shared/` and does not restate them
- accepts the common `lang` and `path` arguments
- supplies its own `references/` (domain checklist, coverage areas, report template)
- ships fixtures and cases in `tests/evals/` before release

## 02 — code-quality-audit (prefix `QUAL`)

Readability and maintainability; implementation-level SOLID; duplication; dead code; excessive complexity; error and exception handling; coding standards (PSR-12, ESLint config as the project defines them); results of already-installed static analysis where it can run without writing anything; technical debt.

Boundary with 01: architecture owns relationships between modules and layers; code quality owns the inside of a class or function.

## 03 — database-audit (prefix `DB`)

Schema and relational design; primary and foreign keys; indexes; query construction; N+1 queries; transaction boundaries; data consistency; migration quality; data access patterns.

Constraints: schema knowledge comes from migrations, entities and DDL in the repository. No connections to live databases, no executing migrations. Boundary with 01: architecture asks which layer owns a transaction; this audit asks whether the transaction is correct.

## 04 — performance-audit (prefix `PERF`)

Request processing cost; resource and memory use; Node.js event loop blocking; PHP-FPM and OPcache configuration; inefficient execution paths; caching design; database access bottlenecks; concurrency and scalability.

Constraints: static analysis cannot measure. Findings without profiling data are capped at Medium confidence, and the report must not state latency or throughput numbers it did not obtain.

## 05 — integration-audit (prefix `INT`)

REST and other backend APIs; request/response contracts; internal and external service communication; webhooks (including signature verification); message brokers; queue processing; timeouts and retries; idempotency; error propagation; version compatibility.

Constraints: no calls to external services or endpoints.

## full-audit

Starts only after 01–05 are stable. It should run the domain skills (likely as parallel subagents), deduplicate findings that share a root cause, and produce a summary report linking to the five domain reports. It should contain no audit logic of its own.

## Adding a skill: checklist

1. Create `skills/<name>/SKILL.md` using `architecture-audit` as the model.
2. Add `references/` with the checklist, coverage areas and report template.
3. Parameterize `check_report` in `tests/evals/run_evals.py` for the new prefix, section count and command.
4. Add fixtures with planted defects and with correct code that should *not* be flagged.
5. `claude plugin validate . --strict`, then run the full eval suite, including the architecture cases.
6. Bump `version` in `.claude-plugin/plugin.json` and update the README status table.
