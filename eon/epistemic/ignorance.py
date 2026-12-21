# EON 0.3 - Presupuesto de ignorancia. La ignorancia es explicita, estructurada, auditable.
# Nunca decir "no sé" a secas. Decir exactamente qué falta para saber.
import json
from pathlib import Path
IGN_FILE = Path("data/ignorance.jsonl")
def add_ignorance(claim_id: str, missing: list):
    rec = {"claim_id": claim_id, "missing_requirements": missing, "note": "Si falta 1 requisito, el estado no puede ser respaldado."}
    IGN_FILE.parent.mkdir(parents=True, exist_ok=True)
    with IGN_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True)+"\n")
    print(f"Ignorancia registrada para {claim_id}, corazón. Falta: {', '.join(missing)}")
    return rec
