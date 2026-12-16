# Proving architectural findings

Complements the shared finding format with what counts as proof for architectural claims.

## Minimum evidence by claim

| Claim                                | What must have been read and cited                                                                                                                       |
|--------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Circular dependency                  | One `file:line` witness for every edge in the cycle                                                                                                      |
| Business logic in controller/handler | The decision-making lines themselves (branching on domain state, calculations, invariants). Input validation and response shaping are not business logic |
| Data access in wrong layer           | The query or driver call, plus evidence that the project has (or clearly intends) a data layer it bypasses                                               |
| God class / service                  | Its collaborators and at least three unrelated responsibilities, each with a location                                                                    |
| Service locator                      | The runtime `get()` call in a class that is not a factory or composition root                                                                            |
| Middleware order defect              | The registration order, the relevant middleware bodies, and the routes affected                                                                          |
| Domain depends on infrastructure     | The import/use, plus evidence that the file is domain code                                                                                               |
| Improper global provider             | The global declaration, what it exports, and who consumes it                                                                                             |
| Dead component                       | Searches for class name, path, container key and string references, all empty. Otherwise Low confidence                                                  |
| Deviation from declared architecture | The declaration's `file:line` and the contradicting code's `file:line`                                                                                   |

## Refutation questions for Pass 5

Ask these of every candidate before it enters the report.

- Is this the framework's documented convention?
- Is it wiring code (factory, ConfigProvider, `Module` class, composition root, `main.ts`) where container access or
  cross-module knowledge is the whole job?
- Is it test, fixture, migration or generated code?
- Is the import type-only (`import type`), and does that change the runtime claim?
- Is there middleware, a delegator, a global guard or configuration elsewhere that already handles it?
- Is it a deliberate trade-off that is reasonable at this project's size?
- Can I state a concrete future change or failure that this makes harder or more likely? If not, it is Informational at
  most.

## Categories

Use one primary category per finding:

`Module Separation`, `Layer Violation`, `Dependency Cycle`, `Dependency Direction`, `Coupling`, `Cohesion`,
`Dependency Injection`, `Request Pipeline`, `Domain Integrity`, `Abstraction Design`, `Shared Code`,
`Configuration Architecture`, `Cross-Cutting Concerns`, `Framework Convention`, `Architectural Consistency`,
`Dead Architecture`

## Boundary with the security plugin

While reading, you may notice a SQL injection, a committed secret or a missing authorization check. Vulnerabilities are
not engineering findings. If one is serious, mention it in one line in `09-coverage-and-limitations.md` as "Observed
outside this audit's scope" with its location, without a Finding ID and without analysis.

## One root cause, one finding

Twelve controllers querying the database directly is one finding with twelve locations. A God service that also
participates in a cycle is two findings, cross-referenced, because they are fixed differently.
