# Standards baseline (engineering)

What `06-standards-assessment.md` assesses against. Apply only what is relevant to the audited project.

| Reference | Applied as |
|---|---|
| SOLID, cohesion and coupling, dependency direction | Evaluation criteria, with a demonstrated consequence required for a finding |
| Clean Architecture, Hexagonal Architecture, DDD | Lenses. A standard only where the project has adopted one |
| Laminas MVC, Mezzio and NestJS official conventions | Framework conventions for the version the project uses |
| PSR-4, PSR-7, PSR-11, PSR-12, PSR-15 | PHP interoperability and style, where the project uses or configures them |
| The project's own ESLint, TypeScript and static-analysis configuration | Coding standards the project has chosen for itself |
| The project's README, ADRs and `docs/` | Declared architecture, tested against the code |
