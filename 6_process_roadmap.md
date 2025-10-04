### Process Roadmap — Three Passes to Canon

#### Pass 1 — MVP (Local-First Guardrail)
Goal: Ship a working VibeCore workflow with zero ceremony.

**Deliverables**
- `/docs/intent.prompt.md` — Swiss-army template (YAML front-matter)
- `/schemas/run_header.schema.json` — tiny capture schema
- `/scripts/chimera_guard.py` — header + scope + acceptance + GREEN verdict
- `/runs/` — run pages created from template
- Local git hooks:
  - `pre-commit` (bash)
  - `pre-push` (PowerShell)
- `README.md` — 60-second how-to

**Definition of Done:**
- Guard script returns GREEN locally on a sample run page in < 60s.
- Hooks block bad commits/pushes and pass on good ones.
- README “3-step loop” is sufficient for a first-time user to go GREEN.

---

#### Pass 2 — Precision & Team Mode
Goal: Introduce compilation and CI parity without losing speed.

**Additions**
- Compiler: `/runs/<id>.md` → emits `artifacts/{intent,instructions,diff}.json`
- `.github/workflows/chimera-gate.yml` — same guard logic as local script
- Optional `patch_hash` (metadata only)
- `/docs/glossary.md` & `/PULL_REQUEST_TEMPLATE.md`

**Definition of Done:**
- Compiler deterministically emits artifacts from a run page; no manual JSON edits.
- CI runs the same guard and prints the identical GREEN/FAIL line.
- PR template appears with the three checkboxes (goal, triad, low ceremony).


---

#### Pass 3 — Polish & Fundamentals
Goal: Harden ergonomics and test coverage.

**Additions**
- Unit tests for validator edge cases
- Error message polish (file + field + fix)
- 120s-to-green timing check
- Docs cleanup: Solo & Team quickstarts
- Explicit `scope:["*"]` escape hatch with NOTICE

**Definition of Done:**
- Unit tests cover: missing header fields, out-of-scope file, acceptance failure, happy path.
- First clear failure rule is enforced in messages.
- Guard logs NOTICE if > 120s.

---

#### /future Backlog (parked ideas)
- **sleep_cycle/** — nightly consolidation
- **merkle/** — tamper-evident ledger
- **decisions/** — append-only governance record
- **models/** — policy/params overlays
- **sarif/** — static-analysis export
- **pr-bot/** — comment summarizer
- **ui/** — VS Code sidebar for intent capture

| Risk | Mitigation |
|------|------------|
| Scope rule blocks legitimate refactors | Allow `scope:["*"]` with TRUNK sign-off and NOTICE |
| Acceptance flakiness | 60s timeout, no-network rule, minimal scripts |
| Artifact drift via manual edits | Compiler is source of truth; validator detects divergence |
| CI vs local mismatch | Same script (`scripts/chimera_guard.py`) runs in both contexts |

> *Nothing leaves `/future` without a pain case, migration note, and passing spec.*

