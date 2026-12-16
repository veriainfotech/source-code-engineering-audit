# PHP: Laminas MVC and Mezzio checklist

Determine which application model is in use first. They have different conventions; never report one for not looking
like the other.

## Detection

| Signal             | Laminas MVC                                                                                     | Mezzio                                                                                    |
|--------------------|-------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| Composer           | `laminas/laminas-mvc`                                                                           | `mezzio/mezzio`, `mezzio/mezzio-*`                                                        |
| Bootstrap          | `Laminas\Mvc\Application::init()`, `config/application.config.php`, `config/modules.config.php` | `config/container.php`, `config/config.php` with `ConfigAggregator`, `Mezzio\Application` |
| Unit of HTTP logic | `AbstractActionController` / `AbstractRestfulController` actions                                | PSR-15 `RequestHandlerInterface` handlers                                                 |
| Module unit        | `Module.php` + `module.config.php`, loaded by ModuleManager                                     | `ConfigProvider` classes aggregated in `config/config.php`                                |
| Routes             | `router.routes` in module config                                                                | `config/routes.php` or route delegators                                                   |
| Pipeline           | MVC events (`route`, `dispatch`, `render`, ...) and listeners                                   | `config/pipeline.php`, ordered `pipe()` calls                                             |

Projects with a `zendframework/*` or `zendframework/zend-expressive` stack are the predecessors of these; apply the same
checks and record the legacy status. A repository may contain both models; assess each part by its own rules.

## Common to both

- **PSR-4 / Composer:** autoload map versus actual module layout; namespaces that do not match ownership; path
  repositories or internal packages and their declared dependencies versus actual use.
- **ServiceManager:** factories, `aliases`, `invokables`, `delegators`, `abstract_factories`, `shared` flags,
  `ReflectionBasedAbstractFactory` / `ConfigAbstractFactory`. Check for near-identical duplicated factories, aliases
  that hide cross-module coupling, delegators that change behavior invisibly, abstract factories that make dependencies
  undiscoverable.
- **Service location:** `ContainerInterface` or `ServiceLocatorInterface` injected into or fetched from controllers,
  handlers, services or repositories. Container use inside factories, delegators and bootstrap is correct.
- **PSR-11:** application code should depend on `Psr\Container\ContainerInterface` where it legitimately needs a
  container; factory logic should not leak into services.
- **Layering:** services versus repositories/table gateways versus domain objects. `Laminas\Db`, Doctrine
  `EntityManager` or `PDO` inside controllers, handlers or domain classes.
- **Framework leakage:** `Laminas\*`, `Mezzio\*` or PSR-7 types inside domain or business classes that have no reason to
  know about HTTP.
- **Direction between modules:** `use` statements across module namespaces, plus factories that resolve other modules'
  classes.
- **Configuration:** business decisions encoded in config closures; services receiving the whole `config` array instead
  of their own slice; `getenv()`/`$_ENV` reads outside configuration.

## Laminas MVC

- ModuleManager registration versus modules present on disk; module load order dependencies.
- `Module` classes: `getConfig()` is expected; substantial logic in `onBootstrap()` is a smell, especially DB work or
  business rules.
- Controllers: actions should translate HTTP to a service call and back. Look for business rules, persistence and
  oversized multi-purpose controllers. Controller plugins hiding business logic.
- Controller factories versus `$this->getEvent()->getApplication()->getServiceManager()` or similar runtime lookups.
- Route definitions versus controller aliases; child route structure; routes whose controllers belong to another module.
- Event listeners on MVC events used for auth or business flow: event, priority, and whether any route escapes them.
- Forms, input filters and hydrators carrying domain rules that exist nowhere else.

## Mezzio

- `config/pipeline.php` order, read line by line. Typical: `ErrorHandler` outermost; `RouteMiddleware` before anything
  that needs the matched route; authentication/authorization **before** `DispatchMiddleware`; `NotFoundHandler` last.
  Anything piped after `DispatchMiddleware` does not run for requests whose handler returns a response. Also check
  route-specific middleware arrays in `routes.php` before concluding a route is unprotected.
- Middleware responsibilities: cross-cutting work is fine; business workflows are not. Request attributes used as an
  implicit contract between middleware and handlers.
- Handlers: one use case per handler; orchestration delegated to services.
- PSR-7 boundary: `ServerRequestInterface` / `ResponseInterface` should stop at handlers and middleware. Reliance on
  mutation of immutable messages.
- PSR-17: responses and streams created through injected factories versus hard-coded `Laminas\Diactoros\*` construction
  inside handlers or services. Judge by project consistency and actual need; usually Low.
- `ConfigProvider`s: each module owns its dependencies and routes; providers present but not registered in the
  aggregator; one provider configuring another module's services.
- Mezzio does not require controllers, a ModuleManager or MVC events. Their absence is never a finding.
