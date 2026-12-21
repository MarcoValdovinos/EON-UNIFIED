# EON 0.3 - Grafo de procedencia. Quien depende de quien.
# Si A depende de B, y B depende de A, es ciclo. Se marca, no se borra, no se declara falso automaticamente.
import json
from pathlib import Path
GRAPH_FILE = Path("data/provenance.jsonl")
def add_dependency(from_id: str, to_id: str):
    rec = {"from": from_id, "depends_on": to_id}
    GRAPH_FILE.parent.mkdir(parents=True, exist_ok=True)
    with GRAPH_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True)+"\n")
    return rec
def load_graph():
    if not GRAPH_FILE.exists(): return []
    return [json.loads(l) for l in GRAPH_FILE.read_text().splitlines() if l.strip()]
