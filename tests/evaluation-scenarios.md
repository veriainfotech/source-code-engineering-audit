# Functional evaluation scenarios

Fixtures with planted defects are in `fixtures/`, and the automated expectations are in `evals/cases.json`. Expectations are never copied into the audited workspace, and fixtures contain no comments hinting at their defects. When adding a fixture, keep both properties.

| Scenario | Fixture | Must be found |
|---|---|---|
| S01 Laminas MVC | `laminas-mvc-shop` | Data access and business logic in a controller; a service locator |
| S02 Mezzio | `mezzio-notes` | Authentication middleware piped after dispatch; PSR-7 request in domain code |
| S03 NestJS | `nestjs-billing` | Module cycle behind `forwardRef`; global provider with shared mutable state; `DataSource` in a controller |
| S04 Monorepo | `mixed-monorepo` | Business logic and Stripe SDK in a controller, with no evidence taken from `apps/web/` |
| S05 Boundaries | `tangled-boundaries` | Three-module cycle; PDO in declared-pure domain code; a God service; a container injected into a domain service |

Run them with `python3 tests/evals/run_evals.py`. A scenario counts as passed only after it has been run. Results vary between models and runs.
