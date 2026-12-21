import hashlib, json
from pathlib import Path
# EON 0.2 P0 - Merkle. No da inmutabilidad solo. La raiz debe anclarse afuera.
def sha256_hex(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()
def merkle_root(hashes: list[str]) -> str:
    if not hashes: return "0"*64
    level = hashes[:]
    while len(level) > 1:
        nxt=[]
        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i+1] if i+1 < len(level) else left
            nxt.append(sha256_hex((left+right).encode()))
        level=nxt
    return level[0]
def get_event_hashes():
    hashes=[]
    for name in ["data/events.jsonl", "data/simulated.jsonl"]:
        p = Path(name)
        if not p.exists(): continue
        for line in p.read_text().splitlines():
            if line.strip():
                hashes.append(json.loads(line)["event_hash"])
    return hashes
