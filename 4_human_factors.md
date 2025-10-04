### Human Factors — Design for Flow

#### Prime Directive
Discipline should *preserve* creativity, not smother it. Chimera-Trunk enforces rigor through automation, not ceremony.

#### UX Rules
1. **Artifacts are compiled, not written.** Humans write intent in Markdown or forms; JSON is build output.
2. **Progressive disclosure:**
   - *Coach Mode* — guided prompts.
   - *Driver Mode* — compact forms.
   - *Ghost Mode* — pre-commit inference.
3a.**Error messages:** file + field + fix. Stop at first clear failure.
3b.**Error Contract**
   - Always: **file + field + fix**.
   - Stop on the **first clear failure**; suggest the smallest edit to proceed.
   - Keep messages ≤ 160 characters; prefer one actionable sentence to a paragraph.

4. **Flow metric:** *120 seconds to GREEN.* If longer, automate the delay.
5. **No bureaucracy in ideation.** `/draft/` and non-artifact branches are free from validation.

#### Emotional Design
Tools should reduce anxiety, not create it. The validator speaks clearly:
- **Fail:** cites specific issue, suggests fix.
- **Green:** single, satisfying confirmation line.

> *The validator is a mentor, not a censor.*

#### UX Anti-Patterns
| Anti-Pattern | Consequence |
|---------------|--------------|
| Long manual forms | Disrupts flow; fix via automation. |
| Silent validation | Breeds mistrust; always show results. |
| Hidden complexity | Causes drift; keep it visible in `/future/`. |

#### Developer Experience Goals
- **Predictability:** same verdict locally and in CI.
- **Instant feedback:** local-first design.
- **Empathy:** design as if debugging at 2 a.m.
- **Readability target:** error and success messages at or below Grade 10 reading level.
- **Timing feedback:** if guard time > 120s, print a NOTICE to nudge simplification.

> *Flow is sacred. Validation should feel like momentum, not friction.*

