### Governance Core — Law, Roles & Immunity

#### Schema as Law

All artifacts are validated against draft-07 schemas with `additionalProperties:false`. Unknown fields are illegal. Versions are pinned (`^1.0$`).

> *The schema is law; the validator is the judge.*

#### Validator as Arbiter

The validator enforces:

- Structural schema compliance.
- Cross-file run\_id consistency.
- Role-based authorship:
  - `intent.json` → TRUNK only.
  - `instructions.json`, `diff.json` → BRANCH only.
- Scope discipline: all changed files ⊆ `scope[]`.
- Acceptance: pass/fail check from block or script.

#### Roles

| Role       | Responsibility                          | Authorized Files                 |
| ---------- | --------------------------------------- | -------------------------------- |
| **TRUNK**  | Strategist — defines *why*.             | `intent.json`                    |
| **BRANCH** | Executor — implements *how* and *what*. | `instructions.json`, `diff.json` |

Actor identities are declared in `chimera.yaml` via structured IDs: `username:`, `email:`, `agent:`.

#### Identity Proofing
- `chimera.yaml` entries must use structured IDs: `username:`, `email:`, or `agent:`.
- Agents must declare a stable `agent:` identifier and contact channel for audit.

#### CI as Conscience

`.github/workflows/chimera-gate.yml` executes the validator. Any failure blocks merge. Passing validation emits a single line:

```
[chimera] GREEN: header+scope+acceptance passed.
```

#### Scope Override
`scope: ["*"]` requires an explicit TRUNK sign-off in the run page header and is flagged by the validator with a NOTICE.

#### Governance Rules

1. **Changes to schemas, validator, or CI** require declared intent and migration notes.
2. **Version bumps** must preserve backward compatibility or document migration.
3. **Ceremony containment:** advanced modules stay in `/future/` until justified.

#### Change-Control Checklist (schemas/validator/CI)
- Declared intent with `run_id`.
- Migration notes with risk and rollback.
- Tests updated or added.
- Parallel support for old+new schema when feasible.
- Version bump rationale recorded in `/future/decisions/`.

#### Meta-Governance

Even this doctrine must obey its own rules. Any edit to the Bible or validator passes through intent → diff → validation.

> *The canon enforces itself.*

