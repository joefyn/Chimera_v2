# Chimera-Trunk MVP — One Screen to GREEN

Welcome to your working minimum viable Chimera-Trunk setup.

This repository demonstrates the complete solo+AI development loop: **run → plan → diff → validate → GREEN.**

---

## 🔧 Quickstart

### 1. Install dependencies

```bash
pip install pyyaml
```

### 2. Write a run page

Create a new Markdown file in `/runs/` describing your change goal and acceptance commands. Example:

```bash
cp runs/20251004-auth-refactor-01.md runs/20251005-new-feature.md
```

### 3. Ask the Brain

Use the contents of `brain_prompt_v2.md` as the **system prompt** for your AI conductor. Paste your run page as input. It will generate:

- a TRUNK→BRANCH YAML plan (save to `artifacts/<run_id>.plan.yaml`), and
- three artifacts (`intent.json`, `instructions.json`, `diff.json`).

### 4. Ask the Branch

Use `branch_prompt_v2.md` as the **system prompt** for your AI executor. Feed it the plan YAML. It will create code changes and an execution report.

### 5. Validate

Run the guard locally:

```bash
python scripts/chimera_guard.py artifacts/<run_id>.plan.yaml runs/<run_id>.md artifacts/<run_id>/
```

On success you’ll see:

```
[chimera] GREEN
```

If you see `[REJECT]`, read the message, fix, and rerun.

### 6. Commit and ship

Commit your diff and artifacts together. That’s a validated, reviewable change.

---

## 🧠 What You Have

| File                                                   | Purpose                              |
| ------------------------------------------------------ | ------------------------------------ |
| `1_mandate_and_philosophy.md` → `7_future_register.md` | Core doctrine (the laws)             |
| `brain_prompt_v2.md`                                   | Brain system prompt (conductor)      |
| `branch_prompt_v2.md`                                  | Branch system prompt (executor)      |
| `scripts/chimera_guard.py`                             | The validator enforcing V2 contracts |
| `/runs/`                                               | Human-authored run pages             |
| `/artifacts/`                                          | Machine-generated artifacts          |

---

## 🧩 Pro Tips

- Keep acceptance tests short and local (<60s).
- Expect `[ACCEPT]` or `[REJECT]` prefixes in every acceptance check.
- The guard prints NOTICE if diff or runtime exceeds limits.
- Complexity lives in `/future/`; don’t expand core logic here.

---

## ✅ Your Goal

If you can:

1. Write a run page.
2. Get the Brain’s plan and artifacts.
3. Run the Guard and see `[chimera] GREEN`.

Then your MVP loop is operational. Iterate small, ship often, stay green.

