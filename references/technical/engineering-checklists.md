# Engineering checklists beyond architecture

Used in Pass 4 together with `references/technical/architecture.md`. Each area ends the run with a coverage status in
`09-coverage-and-limitations.md`. A checklist hit is a place to read, not a finding: it becomes a finding only with
evidence and a concrete consequence.

## Code organization and quality (report 12)

- Functions or classes whose branching or number of collaborators makes a change on a main path risky
- Duplicated business rules that can drift apart, with every copy located
- Dead code, only where imports, wiring and string references were all searched
- Exceptions swallowed, rethrown without context or used for ordinary control flow
- Departures from coding standards or static-analysis settings the project itself configures
- Technical debt markers (TODO, suppressions, disabled rules) that sit on important paths

## PHP engineering (report 13)

- `strict_types` and type declaration practice, measured against the project's own convention
- Autoloading and namespace layout against `composer.json`
- Global state, static mutable state, superglobal access outside the entry layer
- Resource and transaction handling on failure paths

## Node.js engineering (report 14)

- Unawaited promises and floating async work on request or job paths
- Synchronous I/O or CPU-heavy work on the event loop
- `tsconfig` strictness versus `any` and unchecked casts at boundaries
- Module-level mutable state shared between requests; shutdown and resource cleanup

## API and service design (report 15)

- Request and response contracts: where they are defined and whether persistence models leak through them
- Consistency of error responses, status codes and pagination across endpoints
- Versioning of externally consumed interfaces

## Database access architecture (report 15)

- Which layer owns queries and which owns transactions
- Multi-write operations without a transaction boundary
- Query-per-item loops visible in code
- Schema knowledge comes from migrations, entities and DDL in the repository. No database connections

## Testing strategy (report 16)

- Test frameworks present and which levels exist (unit, integration, end to end)
- Whether critical business paths have any test, established by reading test files
- Code structure that prevents testing without real infrastructure
- Tests are read, never run. Make no claim about pass rate or measured coverage

## Reliability (report 16)

- Timeouts on outbound calls; retry behavior and its safety
- Idempotency of consumers, webhooks and scheduled jobs
- Partial-failure handling across a write and an external call
- Logging sufficient to diagnose a failed request or job

## Dependencies and components (report 17)

- Lockfile presence and consistency with the manifest
- Overlapping libraries for the same job
- Vendor SDK types spread through business code instead of behind an adapter
- Deprecation or abandonment only where the repository evidences it. Do not assert it from memory. Vulnerability
  assessment belongs to the security plugin

## Categories

For findings from these areas, use one of: `Code Quality`, `Error Handling`, `Technical Debt`, `PHP Engineering`,
`Node.js Engineering`, `API Design`, `Data Access`, `Testing`, `Reliability`, `Dependencies`.
