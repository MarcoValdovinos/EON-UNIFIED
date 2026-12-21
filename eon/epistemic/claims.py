# EON 0.3 - Claims con evidencia a favor y en contra, conservadas.
# Un Claim NO se borra cuando aparece su negacion. Se marca contradictorio y se conservan ambas procedencias.
import json
from pathlib import Path
from eon.epistemic.four_values import evaluate, EpistemicState

CLAIMS_FILE = Path("data/claims.jsonl")

def load_claims():
    if not CLAIMS_FILE.exists(): return []
    out=[]
    for line in CLAIMS_FILE.read_text().splitlines():
        if line.strip(): out.append(json.loads(line))
    return out

def add_claim(claim_id: str, statement: str, support_ids: list, refute_ids: list):
    # support_ids = evidencias que respaldan, refute_ids = evidencias que refutan. Pueden coexistir.
    state = evaluate(bool(support_ids), bool(refute_ids))
    claim = {
        "schema": "EON-CLAIM-0.3",
        "claim_id": claim_id,
        "statement": statement,
        "supporting_evidence": support_ids,
        "refuting_evidence": refute_ids,
        "epistemic_state": state.value,
        "note": "A y no-A pueden coexistir. Nunca se elimina una por la otra.",
    }
    CLAIMS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with CLAIMS_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(claim, ensure_ascii=False, sort_keys=True)+"\n")
    print(f"Claim {claim_id} creado, corazón. Estado: {state.value} - Apoyo: {len(support_ids)} - Refutación: {len(refute_ids)}")
    return claim

def get_state(claim_id: str):
    for c in load_claims():
        if c["claim_id"]==claim_id:
            return c["epistemic_state"]
    return "desconocido"
