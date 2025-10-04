### VibeCore Workflow — Solo & CI

#### Core Intent

Provide the fastest, most reliable guardrail for AI-assisted changes — **local-first**, with a seamless path to CI.

#### The VibeCore Solo Flow

```
/docs/intent.prompt.md          # Swiss-army template (YAML front-matter)
/runs/YYYY-MM-DD-slug.md        # Run page created from template
/schemas/run_header.schema.json # Tiny capture schema
/scripts/chimera_guard.py       # Header + scope + acceptance + GREEN verdict
```

##### The Loop (Solo Dev)

1. Copy the template → `runs/YYYY-MM-DD-slug.md`.
2. Fill in header (goal, why, scope, acceptance\_tests).
3. Run `python scripts/chimera_guard.py`.
4. Paste printed `patch_hash` into header if applicable.
5. Re-run guard → expect **[chimera] GREEN: header+scope+acceptance passed.**
6. Commit; pre-commit hook enforces the same.

> *Instant feedback; 60 seconds to GREEN.*

##### Git Hooks (MVP)

- `.git/hooks/pre-commit` → runs the guard (bash).
- `.git/hooks/pre-push` → runs the guard (PowerShell).

##### Hook Snippets

**.git/hooks/pre-commit (bash)**
```bash
#!/usr/bin/env bash
python scripts/chimera_guard.py || exit 1
#!/usr/bin/env pwsh
python scripts/chimera_guard.py
if ($LASTEXITCODE -ne 0) { exit 1 } else { exit 0 }

#### The Team/CI Flow

- The same `scripts/chimera_guard.py` runs in GitHub Actions.
- `.github/workflows/chimera-gate.yml` calls it on PR.
- Prints the same **GREEN/FAIL** verdict.

#### Scope & Acceptance Rules

- Changed files ⊆ `scope[]` from header.
- Acceptance block (or `/runs/<id>.sh`) must exit 0 within 60s.
- Disallowed in acceptance: `curl|wget|scp|rsync`.

#### Patch Hash

Optional for solo use — a cheap tamper signal. Included in run header; stored as metadata, not in core schemas.

##### Sample Run Page (minimal)
```md
---
run_id: 2025-10-04-vibecore-spinup
goal: "Guard script GREEN on sample change"
why: "Prove the loop is fast and safe"
scope: ["cli", "validators"]
non_goals: ["docs rewrite", "new deps"]
acceptance_tests:
  - "Guard prints GREEN"
refactor: false
# patch_hash: "<filled by guard output>"
---

## Acceptance:
python - <<'PY'
import sys; sys.exit(0)
PY

#### Scope Escape Hatch
`scope: ["*"]` is permitted only with an explicit NOTICE from the guard and a TRUNK sign-off on the run page.

#### Upgrade Path

- Pass 1 (Solo): pre-commit hooks only.
- Pass 2 (Precision): add compiler + CI workflow.
- Pass 3 (Polish): add tests, error polish, docs.

> *One script to rule them all — same logic locally and in CI.*

