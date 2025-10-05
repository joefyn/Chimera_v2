import json, re
from pathlib import Path
def die(m): print(f"[REJECT] {m}"); raise SystemExit(1)
p = Path("brain/canon/pending/2025-10-05-ph-canon.md")
if not p.exists(): die("pending canon missing")
txt = p.read_text(encoding="utf-8").lower()
if "status: provisional" not in txt: die("provisional status not declared")
if "sunset_days:" not in txt: die("missing sunset policy")
for f in ["brain/tools/templates/migration.md","brain/tools/templates/canon_proposal.md"]:
    if not Path(f).exists(): die(f"template missing: {f}")
bundle = ""
for f in ["docs/3_vibe_core_workflow.md","docs/5_governance_core.md","src/ai/prompts/constitution.md"]:
    fp = Path(f)
    if fp.exists(): bundle += fp.read_text(encoding="utf-8")
domains = ["mandate","architecture","workflow","human","governance","process","future","brain"]
miss = [d for d in domains if d not in bundle]
if miss: die(f"missing domains: {miss}")
hf = Path("docs/4_human_factors.md").read_text(encoding="utf-8")
if not re.search(r"generic.*160", hf, re.I|re.S): die("crisis policy not documented (generic, ≤160)")
j = json.loads(Path("future/models/patterns.json").read_text(encoding="utf-8"))
want = set(["panic","abort","crash","fail fast","halt","emergency stop"])
have = set(j.get("panic_guard_words",[]))
if want - have: die(f"panic words incomplete: {sorted(list(want-have))}")
schema = json.loads(Path("src/domain/stateSchema.json").read_text(encoding="utf-8"))
if not str(schema.get("version","")).startswith("1.0"): die("schema must remain 1.0")
if not Path("future/decisions/20251005-v1-to-v1_1-artifact_fields-migration.md").exists(): die("1.1 migration stub missing")
print("[ACCEPT] canon checks passed")
