# Plugin validation

How to check the plugin itself. Run from the repository root.

## 1. Official validator

```sh
claude plugin validate . --strict
```

Expected: `Validation passed`, exit code 0.

## 2. Standard layout, agents and internal references

```sh
python3 tests/check_structure.py
```

Expected: `structure OK`.

## 3. English only

```sh
python3 tests/check_english_only.py
```

Expected: `0 item(s) flagged`.

## 4. Loading and discovery

```sh
claude --plugin-dir . plugin details source-code-engineering-audit
```

Expected inventory: 3 skills (`architecture-audit`, `architecture-re-audit`, `full-audit`) and 1 agent (`findings-validator`).

## 5. End to end

```sh
python3 tests/evals/run_evals.py
```

Calls the Claude API and costs tokens. Checks file names, frontmatter, template headings, finding format and citations on real runs.
