# Plugin architecture

```text
.claude-plugin/          manifest + single-plugin marketplace definition
skills/<domain>-audit/   one independently invocable skill per audit domain
  SKILL.md               orchestration only: arguments, what to load, the passes, self-check
  references/            domain-specific methodology, checklists, report template
agents/                  optional read-only subagents
shared/                  standards common to every audit skill
tests/fixtures/          small backend applications with known properties
tests/evals/             end-to-end runner and expectations
```

## Where a rule belongs

| Rule | Single source |
|---|---|
| Read-only policy, git protocol, the six passes, working at scale | `shared/audit-methodology.md` |
| What counts as backend | `shared/backend-scope.md` |
| Severity and confidence | `shared/severity-classification.md` |
| Arguments, output naming, finding format, evidence rules, language handling | `shared/reporting-standard.md` |
| Architecture checklist and coverage areas | `skills/architecture-audit/references/architecture-methodology.md` |
| Proof standards for architectural claims | `skills/architecture-audit/references/evidence-and-findings.md` |
| Framework checks | `skills/architecture-audit/references/{php-laminas-mezzio,nodejs-nestjs}.md` |
| Report sections | `skills/architecture-audit/references/report-template.md` |

A rule that would apply unchanged to the database audit goes in `shared/`. A rule that would not goes in the skill's `references/`. Do not restate shared rules in a skill; point to them.

## Loading model

`SKILL.md` stays short and loads files on demand through `${CLAUDE_PLUGIN_ROOT}` (shared) and `${CLAUDE_SKILL_DIR}` (skill-local). Framework references are read only after that framework is detected, so a NestJS audit does not spend context on Mezzio pipeline rules.

## Subagents

`architecture-reviewer` has only `Read`, `Glob`, `Grep`. The skill may use it for an independent refutation pass on large codebases; small audits verify inline. The report is always written by the main session.

## Evals

The runner copies each fixture into a fresh temporary git repository. Expectations live in `tests/evals/cases.json` and are never copied, and fixtures contain no comments hinting at their defects. When adding a fixture, keep both properties.
