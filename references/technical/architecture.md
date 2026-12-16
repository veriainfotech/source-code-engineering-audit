# Architecture methodology

Domain-specific content for the six shared passes.

## Pass 1: discovery

- Manifests and lockfiles (read, never touch): runtime version constraints, framework versions, autoload/path mappings.
- Entry points: web front controller or `main.ts`, CLI binaries, workers, cron/scheduler entries, container `CMD`, queue
  consumers.
- Bootstrap chain: follow it from the entry point to the point where routes and the container are ready.
- Declared architecture: README, ADRs, `docs/`. Record what is *claimed*; it becomes a hypothesis to test in Pass 4,
  never a description to copy.

## Pass 2: inventory

For each item record location and a one-line responsibility derived from its code.

- Modules / bounded areas, and how each is registered
- HTTP surface: routes and the controller/handler each resolves to
- Request pipeline: middleware and framework-level stages, in execution order
- Business logic: services, use cases, command/query handlers
- Data access: repositories, gateways, ORM usage, raw drivers
- Domain model: entities, value objects, or the absence of a distinct model
- Contracts: interfaces, abstract classes, injection tokens, and who implements them
- Construction: factories, providers, container configuration
- Asynchronous work: events and listeners, queues, workers, schedulers
- External adapters: HTTP clients, mailers, payment, storage, brokers
- Configuration: where it is defined, how it reaches code, who reads env directly
- Logging and error handling: where exceptions are caught and translated
- Shared/common code and cross-cutting concerns (auth, tenancy, transactions, caching)

## Pass 3: relationships

1. **Module graph.** For each module, search its files for references to other modules' namespaces or paths. Build an
   adjacency list: `A -> B` with one `file:line` witness per edge.
2. **Wiring graph.** Add edges that exist only through the container: factories resolving another module's services,
   string keys, aliases, tokens, global providers.
3. **Cycles.** Walk the adjacency list. Look for cycles of length 3+ explicitly; pairwise inspection misses them. A
   reported cycle needs a witness for *every* edge.
4. **Direction.** Determine the intended direction (from layout and majority usage), then list edges that run against
   it.
5. **Fan-in / fan-out.** Note modules and classes with unusually many dependents or dependencies, with counts.
6. **Hidden coupling.** Static state, singletons, shared mutable services, shared tables written by several modules,
   event names used as implicit contracts, container access at runtime.
7. **Paths.** Trace a representative write request from route to persistence. Trace an async path if present.

Label every relationship **confirmed** (witnessed by import or wiring) or **inferred** (deduced from naming, convention
or dynamic resolution). In Mermaid, confirmed edges are solid (`-->`) and inferred edges are dashed (`-.->`).

## Pass 4: evaluation checklist

First state what the project appears to be optimizing for (small CRUD service, modular monolith, layered enterprise app,
hexagonal core, ...) and how large it is. Evaluate against that.

### Structure and modules

- Module boundaries that cut through a single responsibility, or bundle unrelated ones
- Oversized modules; God classes and God services (judge by number of unrelated reasons to change and collaborators;
  line count is only a lead)
- Duplicate modules or responsibilities
- Circular dependencies, direct and indirect
- Reaching into another module's internals instead of its public surface
- "Shared"/"Common" code that depends on feature modules or has become a dumping ground
- Disconnected components, only where verified (no import, no wiring, no dynamic reference)

### Layers

- Business rules in controllers, handlers, middleware, factories or listeners
- Data access in controllers or other components that otherwise have a data layer available
- Infrastructure or transport types (PDO, ORM clients, HTTP requests, vendor SDKs) in domain code
- Layers skipped or called upward
- Pass-through layers that add indirection and no decision

### Principles

- SRP and cohesion; coupling between modules
- Dependency inversion: who owns the interface, and which way the compile-time dependency points
- Interface segregation: consumers forced to depend on wide contracts
- Explicit dependencies versus service location and global state
- Missing abstractions at boundaries that demonstrably vary or need isolation; unnecessary abstractions where nothing
  varies
- Consistency: the same problem solved in structurally different ways across modules
- Conformance: where the code departs from the architecture the project declares

Clean Architecture, Hexagonal and DDD are lenses. Apply one as a standard only if the project has adopted it.

### Cross-cutting

- Where authentication/authorization is enforced, and whether pipeline structure lets requests bypass it
- Where transactions begin and end, as a question of which layer owns them
- Exception translation between layers
- Configuration access: centralized versus scattered env/global reads

## Pass 5: verification

See `references/methodology/evidence-validation.md`.

## Pass 6: completeness

Architecture coverage areas for `09-coverage-and-limitations.md`. Each gets a status, as does each area in
`engineering-checklists.md`:

1. Entry points and bootstrap
2. Module structure and registration
3. Dependency injection and construction
4. Routing and controllers/handlers
5. Middleware / request pipeline
6. Business logic placement
7. Data access boundaries
8. Domain model
9. Interfaces and contracts
10. Module dependency graph and cycles
11. Events, queues and background processing
12. External service adapters
13. Configuration management
14. Logging and exception handling
15. Shared components
16. Cross-cutting concerns
17. Framework-specific conventions
18. Conformance to declared architecture
