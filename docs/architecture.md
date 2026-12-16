# Plugin architecture

`source-code-engineering-audit` and `source-code-security-audit` have the same layout. A change to the layout is made in both.

## Where a rule belongs

| Rule | Single source | Same in both plugins? |
|---|---|---|
| Arguments, output location, frontmatter, Finding IDs, statuses, re-audit rules, delivery message | `references/reporting/unified-audit-report-standard.md` | Byte-identical |
| Sections of report files `00` to `10` | `templates/` | Byte-identical |
| Orchestration steps | `skills/*/SKILL.md` | Identical except names |
| What each step means for this domain, including agent selection | `references/methodology/audit-methodology.md`, section "Domain workflow" | Domain-specific |
| What is in and out of scope | `references/methodology/audit-scope.md` | Domain-specific |
| Proof standards | `references/methodology/evidence-validation.md` | Domain-specific |
| Priority calibration | `references/methodology/risk-assessment.md` | Domain-specific |
| Specialist report files and finding domain details | `references/methodology/reporting-methodology.md` | Domain-specific |
| Checklists, frameworks, standards | `references/technical/`, `references/frameworks/`, `references/standards/` | Domain-specific |

Do not restate a rule in a second file; point to its source.

## Skills

- `architecture-audit` performs an initial audit.
- `architecture-re-audit` reads the audit skill, adds baseline handling and revalidation.
- `full-audit` holds no audit logic. It runs the audit skills listed in its `SKILL.md`.

All skills set `disable-model-invocation: true` and therefore read each other's `SKILL.md` instead of invoking each other.

## Subagents

Every agent has exactly `tools: Read, Grep, Glob`. Reports are always written by the main session. Both plugins have a `findings-validator`.

## Loading model

Files are loaded on demand through `${CLAUDE_PLUGIN_ROOT}`. Framework references are read only when that framework is present. The `allowed-tools` entries in each skill grant the reads under the plugin directory, including for subagents.

## Roadmap

Possible dedicated skills, none implemented: code quality, database, performance and integration audits. A skill directory is added only when it is implemented and has passing evals, and it is then added to `full-audit`.
