# Node.js: NestJS checklist

Audit the Nest application as a graph of modules and providers. A review that would read the same for an Express app has
not done its job.

## Detection and discovery

- `@nestjs/core` version, platform (`platform-express` / `platform-fastify`), `nest-cli.json` (including monorepo
  `projects`), `tsconfig` path aliases.
- Package manager from the lockfile: `package-lock.json` (npm), `pnpm-lock.yaml` (pnpm), `yarn.lock` (yarn). Workspaces
  and internal packages.
- Entry points: every `NestFactory.create`, `createMicroservice`, `createApplicationContext`; `connectMicroservice`;
  standalone workers.
- `main.ts`: global pipes, guards, interceptors, filters, prefix, versioning. Note that `app.useGlobal*()` registrations
  cannot inject dependencies the way `APP_*` providers do.

## Module graph

- Root `AppModule`: composition only, or business providers and controllers accumulating there.
- For each `@Module`: `imports`, `controllers`, `providers`, `exports`. Reconstruct who can inject what.
- Exports that expose internals (repositories, low-level clients) rather than a feature's public service.
- The same provider class listed in `providers` of several modules (creates separate instances, bypasses the owning
  module).
- Deep relative imports into another feature's files that sidestep the module system.
- `@Global()` modules: what they export and who consumes it. Global configuration or logging is normal; global business
  services are suspect.
- Dynamic modules (`forRoot`, `forFeature`, `register*`) and where they are configured.

## Cycles and forwardRef

- Search for every `forwardRef(`. For each, reconstruct the cycle it resolves, cite both directions, and state the
  architectural reason it exists (misplaced responsibility, missing third module, event that should replace a call, or a
  legitimate tight pair).
- `forwardRef` is evidence of a cycle, not the defect itself. `ModuleRef.get(..., { strict: false })` can hide the same
  thing.
- Look for longer cycles (A → B → C → A) in module imports and in file imports, including through barrel `index.ts`
  files. Distinguish `import type` edges, which vanish at runtime.

## Layers and components

- Controllers: transport concerns only. Look for `DataSource`, `EntityManager`, `@InjectRepository`, `PrismaService`,
  Mongoose models or vendor SDKs used directly, and for business decisions.
- Services: God services (many injected collaborators across unrelated features); HTTP types (`Request`, `Response`) or
  `HttpException` deep in domain logic.
- Repository abstraction: not required. Injecting a TypeORM repository or Prisma client into a feature service is a
  legitimate design. Report its absence only where a concrete boundary problem follows.
- CQRS: not required. Assess it only if used, or if a specific observed problem calls for it.
- Guards: authorization placement, global versus route-level, opt-out decorators (`@Public()`), routes that fall outside
  coverage.
- Pipes: validation/transformation versus business rules.
- Interceptors and filters: cross-cutting versus hidden business flow; consistent exception translation.
- Middleware: `configure(consumer)` bindings, order, `exclude()` and `forRoutes()` coverage.

## Async, config, lifecycle

- `@nestjs/event-emitter`, Bull/BullMQ processors, `@nestjs/schedule`, microservice handlers: who publishes, who
  consumes, where the handler's business logic lives, whether workers share or duplicate logic with the HTTP path.
- Request-scoped providers and how scope propagates up the injection chain.
- `ConfigModule` usage versus scattered `process.env` reads.
- Lifecycle hooks (`onModuleInit`, `onApplicationBootstrap`, shutdown hooks): ordering dependencies and business work
  hidden in them.
- Cross-module communication: injected exported services, events, or shared database tables written by multiple modules.
