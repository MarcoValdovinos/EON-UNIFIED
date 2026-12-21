import json, hashlib, os
from pathlib import Path
from datetime import datetime, timezone
from eon.integrity.merkle import merkle_root, get_event_hashes, get_all_hashes, get_all_hashes
from eon.core.canonical import canonical_bytes
# Checkpoint = raiz Merkle + secuencia + hash checkpoint anterior + firma
# Se publica en EON-ANCHORS, repo separado. GitHub es primer anclaje, no garantia absoluta.
def create_checkpoint():
    from cryptography.hazmat.primitives import serialization
    key_dir = Path.home() / ".eon_keys"
    pw = os.environ.get("EON_PASS", "eon1234")
    priv_pem = (key_dir / "key_test_only.pem").read_bytes()
    priv = serialization.load_pem_private_key(priv_pem, password=pw.encode())
    hashes = get_all_hashes()  # EON 0.4: incluye claims + ignorancia + procedencia
    root = merkle_root(hashes)
    ckpt_dir = Path("data/checkpoints")
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    prev = "0"*64
    existing = sorted(ckpt_dir.glob("checkpoint-*.json"))
    seq = len(existing) + 1
    if existing:
        prev_data = json.loads(existing[-1].read_text())
        prev = prev_data["checkpoint_hash"]
    body = {
        "schema": "EON-CHECKPOINT-0.2-P0",
        "sequence": seq,
        "merkle_root": root,
        "event_count": len(hashes),
        "previous_checkpoint_hash": prev,
        "created_at": datetime.now(timezone.utc).isoformat() + " [DECLARED, NO CONFIABLE]",
        "key_id": "KEY-TEST-001",
        "key_type": "TEST_ONLY",
    }
    chash = hashlib.sha256(canonical_bytes(body)).hexdigest()
    body["checkpoint_hash"] = chash
    sig = priv.sign(bytes.fromhex(chash))
    body["signature"] = sig.hex()
    out = ckpt_dir / f"checkpoint-{seq:04d}.json"
    out.write_text(json.dumps(body, ensure_ascii=False, sort_keys=True, indent=2))
    print(f"Checkpoint {seq} creado, corazón. TEST_ONLY.")
    print("Merkle root:", root)
    print("Eventos:", len(hashes))
    print("Archivo:", out)
    print("Este archivo va a EON-ANCHORS, repo separado, corazón. No se queda solo aquí.")
    return body
if __name__=="__main__":
    create_checkpoint()
