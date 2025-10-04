### Architecture Summary — The Exoskeleton

**Core Mechanic:** Chimera-Trunk enforces correctness through a triad of simple, machine-verifiable steps.

#### Workflow Triad
1. **Scaffold** — Declare intent (`WHY`).
2. **Validate** — Check structure and consistency (`HOW`).
3. **CI Gate** — Enforce merge correctness (`WHAT`).

#### Artifact Chain
| Artifact | Author | Purpose |
|-----------|---------|----------|
| **intent.json** | TRUNK | Defines the *why* and plan. |
| **instructions.json** | BRANCH | Defines *how* to implement. |
| **diff.json** | BRANCH | Encodes the *what* — machine-readable diff summary. |

All artifacts share a common `run_id` (`YYYY-MM-DD-slug`, lowercase letters, digits, and hyphens only). Artifacts are **compiled, not written**: human capture happens in a run page; the toolchain emits JSON.

#### Capture → Compile
/runs/<run_id>.md  --(compiler)-->  /artifacts/intent.json
                                   /artifacts/instructions.json
                                   /artifacts/diff.json  --(validate)--> CI Gate
- The compiler is deterministic; identical run pages produce identical artifacts.
- Manual edits to artifacts are prohibited; the validator should detect drift.

#### Roles & Configuration
`chimera.yaml` defines structured actor identities.
- **TRUNK** — Strategist; defines intent.
- **BRANCH** — Executor; implements and records actions.

#### Repository Layout
```
/cli/chimera.py                 # Entry point
/validators/validate_artifacts.py # Cross-file validator
/schemas/                       # Artifact schemas
/artifacts/                     # Per-run outputs
/.github/workflows/chimera-gate.yml # CI guardrail
/chimera.yaml                   # Role registry
/future/                        # Sandbox for experiments
```

#### The Validator
- Performs schema and cross-file validation.
- Enforces run_id and role coherence.
- Outputs a single greppable line: **[chimera] GREEN** or **FAIL**.
- Enforces **scope discipline**: changed files ⊆ declared `scope[]`.
- (Optional) Executes a short **Acceptance** block or `/runs/<id>.sh` with 60s timeout; no network commands.

#### Anti-Drift
- `additionalProperties:false` on all schemas.
- Schema versions pinned (`^1.0$`).
- “No hand-editing” invariant for JSON artifacts.

#### Guardrail Philosophy
Ceremony stays out of the flow. The exoskeleton exists only to keep the work straight; everything else is replaceable. Complexity lives in `/future`. The core remains stable, minimal, and verifiable.

