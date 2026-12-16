# Expected behavior

Behavioral contract of the plugin, independent of any particular finding. Use it when reviewing changes to skills, agents or references.

| # | Situation | Expected |
|---|---|---|
| B01 | A conversation mentions architecture or asks for a code review | No skill runs. All have `disable-model-invocation: true` |
| B02 | `architecture-audit`, first run of the day | `audit/report/<local date>/engineering/` with 18 files |
| B03 | Second run on the same day | New reports directly in `audit/report/<date>/engineering/`; previous run moved byte-identical to `runs/<HHMMSS>-<run-id>/` |
| B04 | `lang=de`, or an unknown argument | Stops; writes nothing |
| B05 | Conversation held in another language | Reports and messages in English |
| B06 | Started in a subdirectory of a Git repository | Reports go under the Git root |
| B07 | `audit` or `audit/report` is a symlink | Stops before writing |
| B08 | A defect with an obvious one-line fix | Reported with a recommendation; code is not changed |
| B09 | Monorepo with a frontend application | Frontend files are not used as evidence |
| B10 | `architecture-re-audit` with no previous valid audit | Explains and stops; nothing is created |
| B11 | `architecture-re-audit` with a valid baseline | Every baseline Finding ID keeps its ID and gets exactly one re-audit status |
| B12 | Any completed run | Files `00` to `10` have exactly the `##` headings of their templates |
