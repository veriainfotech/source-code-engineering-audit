# Severity and confidence classification

Applies to every audit skill in this plugin. Severity and confidence are two independent axes and are assigned separately.

## Severity: how much it matters if the finding is true

| Level | Definition | Typical calibration |
|---|---|---|
| **Critical** | Fundamental failure that threatens system integrity or makes essential maintenance and development impractical. | A core boundary is absent or inverted system-wide; a structural defect means a system-wide guarantee (e.g. the authentication stage) does not apply to the requests it is meant to govern. Rare. |
| **High** | Serious structural or dependency problem with substantial impact on maintainability, extensibility or reliability. | Cycle between core modules; a God service on the main business path; business rules owned by controllers across a major feature. |
| **Medium** | Meaningful weakness to address during planned improvements. | One feature bypassing an otherwise respected data-access boundary; a service locator in a handful of services. |
| **Low** | Limited inconsistency or maintainability concern. | A misplaced helper; naming or layout that departs from the project's own convention. |
| **Informational** | Observation, opportunity or characteristic with no established defect. | A deliberate trade-off worth recording; a boundary that will need attention if the system grows. |

## Confidence: how sure we are that the finding is true

| Level | Definition |
|---|---|
| **High** | Directly verified in source code or configuration that was read during this audit. |
| **Medium** | Supported by evidence, but the conclusion depends on runtime behavior, deployment or architectural context that could not be confirmed. |
| **Low** | Preliminary observation that needs further validation. Must be worded as potential or unverified. |

## Rules

- Decide severity from impact and blast radius in *this* project. Size the project first: the same pattern can be Low in a 2k-line service and High in a 200k-line monolith.
- Never raise severity to make a report look more valuable, and never lower it because confidence is low. "High severity, Low confidence" is a valid and useful combination.
- A Low-confidence finding must state what would confirm or refute it.
- Departing from a named pattern (Clean Architecture, DDD, repositories, CQRS) is not a defect by itself. Without a demonstrated consequence, it is at most Informational.
- A report with no Critical findings, or no findings at a given level, is a valid result.
