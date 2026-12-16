# Priority and confidence calibration (engineering)

Applies to every audit skill in this plugin. The priority levels, verification statuses and confidence levels are
defined in `${CLAUDE_PLUGIN_ROOT}/references/reporting/unified-audit-report-standard.md`. This file calibrates them for
engineering findings. Priority and confidence are independent axes and are assigned separately.

## Priority: how much it matters if the finding is true

| Priority        | Engineering definition                                                                                          | Typical calibration                                                                                                                                                                              |
|-----------------|-----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `CRITICAL`      | Fundamental failure that threatens system integrity or makes essential maintenance and development impractical. | A core boundary is absent or inverted system-wide; a structural defect means a system-wide guarantee (e.g. the authentication stage) does not apply to the requests it is meant to govern. Rare. |
| `HIGH`          | Serious problem with substantial impact on maintainability, extensibility or reliability.                       | Cycle between core modules; a God service on the main business path; business rules owned by controllers across a major feature.                                                                 |
| `MEDIUM`        | Meaningful weakness to address during planned improvements.                                                     | One feature bypassing an otherwise respected data-access boundary; a service locator in a handful of services.                                                                                   |
| `LOW`           | Limited inconsistency or maintainability concern.                                                               | A misplaced helper; naming or layout that departs from the project's own convention.                                                                                                             |
| `INFORMATIONAL` | Observation, opportunity or characteristic with no established defect.                                          | A deliberate trade-off worth recording; a boundary that will need attention if the system grows.                                                                                                 |

## Confidence: how sure we are that the finding is true

| Confidence | Definition                                                                                                                                      |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `HIGH`     | Directly verified in source code or configuration that was read during this audit.                                                              |
| `MEDIUM`   | Supported by evidence, but part of the conclusion depends on runtime behavior, deployment or architectural context that could not be confirmed. |
| `LOW`      | Preliminary observation that needs further validation. Cannot be `CONFIRMED`.                                                                   |

## Rules

- Decide priority from impact and blast radius in *this* project. Size the project first: the same pattern can be `LOW`
  in a 2k-line service and `HIGH` in a 200k-line monolith.
- Never raise priority to make a report look more valuable, and never lower it because confidence is low. `HIGH`
  priority with `LOW` confidence is a valid and useful combination.
- A `LOW` confidence finding must state what would confirm or refute it.
- Departing from a named pattern (Clean Architecture, DDD, repositories, CQRS) is not a defect by itself. Without a
  demonstrated consequence, it is at most `INFORMATIONAL`.
- A run with no `CRITICAL` findings, or no findings at a given level, is a valid result.
