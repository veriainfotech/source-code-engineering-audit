# source-code-engineering-audit

## Overview

A Claude Code plugin for evidence-based, read-only source code **engineering** audits. It reconstructs how a backend is actually built (from code, wiring and configuration, not from what its documentation says), evaluates it, and validates each finding before reporting it. Results are written as English Markdown reports into the audited repository.

- Plugin: `source-code-engineering-audit` (version 0.5.0)
- Marketplace: `veria-engineering`
- Primary command: `/source-code-engineering-audit:architecture-audit lang=en`

## Purpose and Scope

Use it to understand the engineering health of a PHP or Node.js backend: its structure, what will be expensive to change, and what to fix first.

In scope: server-side code and the configuration that determines how it is built and wired. Out of scope: frontend code, UI/UX, infrastructure, and security vulnerability assessment (that is the separate `source-code-security-audit` plugin).

Details: [audit-scope.md](references/methodology/audit-scope.md).

## Features

- Software architecture and design: layers, module boundaries, dependency direction, cycles
- Code organization, code quality, maintainability and technical debt
- Framework implementation, API and service design, database access architecture
- Testing strategy, reliability and dependencies
- Validation of every finding before it is reported
- A re-audit command that verifies fixes and detects regressions
- `path=` to audit one part of a repository
- Explicit coverage and limitations for every run

## Architecture

Both audit plugins have the same layout. Only the domain content differs.

```text
.claude-plugin/          plugin manifest and local marketplace manifest
skills/                  architecture-audit, architecture-re-audit, full-audit
agents/                  read-only subagents
references/methodology/  workflow, scope, evidence rules, risk, reporting
references/reporting/    unified audit report standard (identical in both plugins)
references/standards/    what the audit assesses against
references/technical/    domain checklists
references/frameworks/   PHP and JavaScript/TypeScript framework specifics
templates/               report templates (identical in both plugins)
tests/                   evals, fixtures, structure and English-only checks
docs/                    usage and plugin architecture
```

More in [docs/architecture.md](docs/architecture.md).

## Supported Languages and Frameworks

| Stack | Support |
|---|---|
| PHP + Laminas MVC | Framework-specific checklist |
| PHP + Mezzio | Framework-specific checklist |
| Node.js / TypeScript + NestJS | Framework-specific checklist |
| Other PHP or Node.js backends | Generic methodology and engineering checklists |
| Other languages | Not supported; the audit declines |

Reports are written in English only.

## Specialized Agents

The commands invoke the relevant agents automatically. You never run them yourself.

| Agent | Responsibility |
|---|---|
| `findings-validator` | Independent verification of candidate findings |

## Standards and Methodologies

- SOLID, cohesion and coupling, dependency direction
- Clean Architecture, Hexagonal and DDD as lenses, applied as a standard only where the project has adopted them
- Conventions of Laminas MVC, Mezzio and NestJS
- PSR standards and the coding standards the audited project configures for itself

## Installation

Requires Git and Claude Code with plugin support (verified on 2.1.348).

The installation model is: clone the Git repository, register the clone as a local marketplace, install the plugin from it at user scope. Run these **shell commands in a terminal**; they are not messages to paste into a Claude Code conversation.

```bash
PLUGIN_HOME="$HOME/Documents/projects/ai-plugins"

mkdir -p "$PLUGIN_HOME"

git clone https://github.com/veriainfotech/source-code-engineering-audit.git \
  "$PLUGIN_HOME/source-code-engineering-audit"

claude plugin marketplace add \
  "$PLUGIN_HOME/source-code-engineering-audit"

claude plugin install \
  source-code-engineering-audit@veria-engineering \
  --scope user
```

If you already have the clone, skip `git clone`. This is done once: a user-scope installation is available in every project, and you do not register the marketplace again per project. Keep the cloned directory in place, because Claude Code loads the plugin from it.

## Verification

```bash
claude plugin marketplace list
claude plugin list
```

`veria-engineering` should appear as a marketplace and `source-code-engineering-audit@veria-engineering` as an enabled plugin. In a Claude Code session, typing `/source-code-engineering-audit:` should offer the commands listed under Usage.

## Usage

Start Claude Code in the project you want to audit, then type the command in the session:

```text
/source-code-engineering-audit:architecture-audit lang=en
```

This one command runs the complete workflow, including its agents.

| Command | Result |
|---|---|
| `/source-code-engineering-audit:architecture-audit` | Complete engineering audit |
| `/source-code-engineering-audit:architecture-re-audit` | Re-audit against the latest completed engineering audit |
| `/source-code-engineering-audit:full-audit` | Every audit of this plugin (currently `architecture-audit`) |

All three run only when typed explicitly, and all three accept the same optional arguments: `lang=en` (the only supported language) and `path=<directory>`. More in [docs/usage.md](docs/usage.md).

## Report Output Structure

Reports are written to the Git root of the audited project (or the project directory outside Git). The date is the local system date. A run writes 18 files.

```text
audit/
└── report/
    └── <YYYY-MM-DD>/
        └── engineering/
            ├── 00-index.md
            ├── 01-executive-summary.md
            ├── 02-scope-and-methodology.md
            ├── 03-repository-inventory.md
            ├── 04-architecture-and-data-flows.md
            ├── 05-findings.md
            ├── 06-standards-assessment.md
            ├── 07-evidence-and-validation.md
            ├── 08-remediation-roadmap.md
            ├── 09-coverage-and-limitations.md
            ├── 10-re-audit-comparison.md
            ├── 11-software-architecture-and-design.md
            ├── 12-code-quality-and-maintainability.md
            ├── 13-php-engineering.md
            ├── 14-nodejs-engineering.md
            ├── 15-framework-and-api-design.md
            ├── 16-testing-and-reliability.md
            ├── 17-dependencies-and-components.md
            └── runs/
                └── <HHMMSS>-<run-id>/    earlier runs of the same day, same files
```

Files `00` to `10` have the same names and the same section headings in both audit plugins. Files from `11` are specific to this plugin. The newest run is always directly in `engineering/`. Running again on the same day first moves the previous run's reports into `runs/`. Earlier reports are never overwritten or deleted.

## Unified Reporting Standard

Output location, file names, frontmatter, Finding IDs, priorities, statuses and the delivery message are defined in [references/reporting/unified-audit-report-standard.md](references/reporting/unified-audit-report-standard.md), and the sections of each common file in [templates/](templates/). Both ship byte-identical in `source-code-security-audit`. Neither plugin needs the other to work.

Every report file starts with:

```yaml
---
audit_id: <ENG-YYYYMMDD-NNN>
audit_type: engineering
audit_date: <YYYY-MM-DD>
project: <project name>
plugin: source-code-engineering-audit
plugin_version: <version>
report_language: en
audit_status: <completed | completed_with_limitations | incomplete>
---
```

## Finding Format

Findings live in `05-findings.md`: a ledger table, then one entry per finding.

- IDs: `ENG-YYYYMMDD-001`
- Fields: Finding ID, Title, Category, Verification status, Priority, Confidence, Affected component, File path, Line number or range, Evidence, Explanation, Impact, Root cause, Recommendation, Remediation effort, Verification criteria, Related references
- Priority: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `INFORMATIONAL`
- Verification status: `CONFIRMED`, `POTENTIAL`, `NOT_VERIFIED`
- Coverage status: `ASSESSED`, `PARTIALLY_ASSESSED`, `NOT_ASSESSED`, `NOT_APPLICABLE`
- Engineering findings never carry CVSS scores.

## Re-Audit

Run the re-audit command in the same project:

```text
/source-code-engineering-audit:architecture-re-audit lang=en
```

The latest completed run under `audit/report/<date>/engineering/` becomes the baseline. Each of its findings is re-checked against the current code and receives one of `FIXED`, `PARTIALLY_FIXED`, `STILL_PRESENT`, `REGRESSED` or `NOT_REVALIDATED`; new findings are `NEW`. The result is in `10-re-audit-comparison.md`. Reports of the security plugin are never read. Without a valid baseline, the command explains that and writes nothing.

## Local Git Updates

Updates are Git updates of the local clone. There is nothing to reinstall.

1. Check for local changes:

   ```bash
   git -C "$HOME/Documents/projects/ai-plugins/source-code-engineering-audit" status --short
   ```

   If this prints anything, stop: the working tree is dirty. Decide yourself what to do with those changes first. Do not use `git reset --hard` or `git clean`, and do not stash or overwrite work you have not reviewed.

2. With a clean working tree, pull:

   ```bash
   git -C "$HOME/Documents/projects/ai-plugins/source-code-engineering-audit" pull --ff-only
   ```

3. Apply the update: run `/reload-plugins` inside an active Claude Code session, or close and restart Claude Code.

For a plugin installed from a local directory marketplace with a relative source, Claude Code reads the plugin files from the cloned directory (verified on 2.1.348). A version increment is not required for changes to take effect, and `claude plugin update` is not a step in this workflow.

## Versioning

The plugin follows Semantic Versioning. The version is in [.claude-plugin/plugin.json](.claude-plugin/plugin.json) and is written into the frontmatter of every report. Maintainers increase it for releases. It identifies what produced a report; it does not control when a local clone's changes are picked up.

## Security and Safety Boundaries

**Enforced by Claude Code**
- Subagents have only `Read`, `Grep` and `Glob`. They cannot write files, run commands or use the network.
- `Edit` and `NotebookEdit` are removed while a skill is active.
- The skills cannot be started by the model on its own; they run only when you type the command.

**Instructed, not sandboxed**
- The main session needs `Write` for reports and `Bash` for Git, dates and directory creation. That it writes only under `audit/report/` and never installs packages or runs the application is required by its instructions. The plugin ships no hook or OS sandbox that enforces this. Read permission prompts before approving them.

Source code that Claude reads is sent to the model provider configured for your Claude Code, as in any session. Reports quote source code and describe unresolved weaknesses; decide deliberately whether to commit `audit/`.

## Limitations

- Findings come from LLM-driven static review. There will be false negatives and false positives, and runs are not deterministic. Treat the output as input to a human reviewer.
- Nothing is executed, so runtime-only behavior cannot be confirmed.
- Large repositories may be sampled; `09-coverage-and-limitations.md` states what was not read.
- Code quality, testing, reliability and dependency coverage is at checklist depth.

## Troubleshooting

| Problem | Check |
|---|---|
| Commands do not appear | Run `claude plugin list`. If the plugin is missing, repeat the Installation steps. If it is listed, run `/reload-plugins` or restart Claude Code |
| Plugin fails to load after moving files | The registered clone directory must still exist at the path used with `claude plugin marketplace add` |
| An update has no effect | Confirm the pull succeeded in the registered clone, then run `/reload-plugins` or start a new session |
| `git pull --ff-only` fails | The clone has local commits or has diverged. Inspect `git status` and `git log`; do not force the update |
| Permission prompt or denial for plugin files | Approve read access to the clone directory, or add it with `--add-dir` |
| Non-interactive run (`claude -p`) writes nothing | Creating directories and writing reports need permission, e.g. `--permission-mode acceptEdits` with suitable `--allowedTools` |
| A language other than English is refused | Expected. English is the only supported language |

## Development and Validation

From the root of this repository:

```bash
claude plugin validate . --strict               # manifests and component frontmatter
python3 tests/check_structure.py                # standard layout, skills, agents, internal references
python3 tests/check_english_only.py             # flags any non-Latin writing system for review
python3 tests/evals/run_evals.py                # end-to-end evals; calls the Claude API and costs tokens
python3 tests/evals/run_evals.py invalid-lang   # one eval case, by id from tests/evals/cases.json
```

To try uncommitted work from another directory without touching your installation, a developer can start a session with `claude --plugin-dir <path-to-this-clone>`. That is a development aid, not an installation method.

The unified report standard, the templates, the eval runner and both check scripts are duplicated in the security plugin. Change both copies together.
