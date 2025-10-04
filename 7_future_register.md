### Future Register — Ideas in Quarantine

This file records all proposed expansions that are *deliberately excluded* from the core until pain justifies them. Each entry carries a reason and trigger condition.

| Module | Description | Trigger Condition |
|---------|--------------|------------------|
| **sleep_cycle/** | Nightly/periodic consolidation of multiple intents into semantic context. | Team scaling or multi-agent coordination needs context recall. |
| **merkle/** | Tamper-evident audit ledger for compliance environments. | External audit or regulatory requirement. |
| **decisions/** | Append-only decision ledger tracking design or rule changes. | Governance or schema evolution beyond v1.0. |
| **models/** | Policy and parameter overlays for AI collaborators. | Distinct model personas or policy boundaries. |
| **sarif/** | Static-analysis output for tooling integration. | Security or code-quality scanning adoption. |
| **pr-bot/** | Automated PR commenter quoting GREEN verdict and scope summary. | Developer friction or manual review fatigue. |
| **ui/** | VS Code / web UI for quick intent capture and artifact visualization. | Onboarding non-technical contributors. |
| **context_bridge/** | Bi-directional sync with external context stores (e.g. vector DB). | Large-team, multi-repo coordination needs shared memory. |
| **reporting/** | Analytics of validation frequency, drift rates, and average time-to-green. | Leadership visibility or quality metrics request. |

#### Entry Template
```md
- **Name:** <module/>
- **Pain:** <what hurts today>
- **Trigger:** <objective condition>
- **Value:** <what improves>
- **Spec outline:** <1–2 bullets>
- **Exit criteria:** <measurable outcome>

#### Governance Rule for /future
1. Each entry must include a pain description and measurable trigger.
2. Migration requires intent → diff → validator pass.
3. No module graduates without a passing spec and updated schema map.
4. Stale entries (no movement in 60 days) must be re-justified or removed.
5. Graduation requires: passing spec, migration note, and a 1-screen README.

> */future exists to protect the present from unearned complexity.*

