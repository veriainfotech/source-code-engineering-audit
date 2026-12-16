# Backend-only scope

Applies to every audit skill in this plugin.

## In scope

Server-side code and the configuration that determines how it is built, wired or run: HTTP controllers, handlers,
middleware, routes, services, domain code, data access, background workers, schedulers, CLI commands, server-side
integrations, DI/container configuration, bootstrap code, and backend manifests (`composer.json`, a backend
`package.json`, `nest-cli.json`, backend `tsconfig*.json`).

## Out of scope

- Frontend architecture, components, state management, client-side routing
- React, Vue, Angular, Svelte or any other frontend framework code
- HTML, CSS/SCSS, styling, assets
- UI/UX
- Client-side JavaScript/TypeScript
- The presentational content of server-rendered templates (`.phtml`, Twig, Handlebars, EJS)

A server-rendered template enters the audit only as evidence of a backend boundary violation (for example, a template
that opens a database connection). Never assess its markup, styling or UX.

## Establishing the boundary

Do this before building any inventory.

1. Look for workspace definitions (`pnpm-workspace.yaml`, `workspaces` in `package.json`, `nx.json`, `turbo.json`,
   `lerna.json`) and for multiple manifests.
2. Classify each application/package as **backend**, **frontend**, **shared** or **tooling** from evidence:
   dependencies, entry points, build targets. Directory names alone are not evidence (`web/` may be an HTTP layer;
   `client/` may be a server-side API client).
3. A full-stack framework app (Next.js, Nuxt, etc.) is not automatically frontend or backend. Include only clearly
   separable server-side code, and record the limitation.
4. A shared package is in scope only to the extent backend code imports it.
5. Always exclude dependency and generated directories: `vendor/`, `node_modules/`, `dist/`, `build/`, `coverage/`,
   caches, compiled output.
6. Always exclude `audit/report/`: it holds the output of earlier audits and is neither project code nor evidence.

Once a path is classified as frontend, do not read it beyond what classification required, do not cite it as finding
evidence, do not diagram its internals and do not make recommendations about it. A frontend app may appear in a diagram
as a single opaque external client.

The report must list included roots and excluded roots, with the reason for each exclusion.
