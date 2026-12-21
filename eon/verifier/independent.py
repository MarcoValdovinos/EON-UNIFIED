# EON 0.2 P0 - Verificador INDEPENDIENTE.
# REGLA: NO importa eon.core.ledger, NO importa eon.integrity.merkle, NO importa eon.integrity.checkpoints.
# Implementa sus propias comprobaciones. Usa solo: hashlib, json, cryptography (biblioteca reconocida).
# Resultado solo: PASS / FAIL / ANCHOR_CONFLICT
import hashlib, json, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent.parent
DATA = BASE / "data"

def canon(data: dict) -> bytes:
    # Canonicalizacion propia, no importada del escritor, corazon.
    return json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def sha256_hex(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def merkle_root_local(hashes: list[str]) -> str:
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

def verify_file(path: Path, label: str, pubkey):
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    if not path.exists():
        print(f"FAIL {label} - no existe {path}")
        return False, []
    events=[]
    try:
        for line in path.read_text().splitlines():
            if line.strip(): events.append(json.loads(line))
    except Exception as e:
        print(f"FAIL {label} - JSON corrupto: {e}"); return False, []
    prev = "0"*64
    hashes=[]
    for idx, ev in enumerate(events):
        if ev.get("previous_hash") != prev:
            print(f"FAIL {label} - cadena rota en {idx}"); return False, []
        if ev.get("key_type") != "TEST_ONLY":
            print(f"FAIL {label} - key_type no es TEST_ONLY en {idx}"); return False, []
        # Namespace: simulated nunca en events.jsonl, observed nunca en simulated.jsonl
        if path.name=="events.jsonl" and ev.get("namespace")=="simulated":
            print(f"FAIL {label} - simulated mezclado en observed en {idx}"); return False, []
        if path.name=="simulated.jsonl" and ev.get("namespace")!="simulated":
            print(f"FAIL {label} - observed mezclado en simulated en {idx}"); return False, []
        body = {k:v for k,v in ev.items() if k not in ("event_hash","signature")}
        calc = sha256_hex(canon(body))
        if calc != ev.get("event_hash"):
            print(f"FAIL {label} - hash incorrecto en {idx}"); return False, []
        try:
            pubkey.verify(bytes.fromhex(ev.get("signature","")), bytes.fromhex(ev.get("event_hash","")))
        except Exception:
            print(f"FAIL {label} - firma invalida en {idx}"); return False, []
        hashes.append(ev.get("event_hash"))
        prev = ev.get("event_hash")
    print(f"PASS {label} - Eventos: {len(events)}")
    return True, hashes

def verify_checkpoint(all_hashes, pubkey):
    ckpt_dir = DATA / "checkpoints"
    files = sorted(ckpt_dir.glob("checkpoint-*.json"))
    if not files:
        print("FAIL checkpoint - no hay checkpoint"); return False
    last = json.loads(files[-1].read_text())
    # Verifica firma de checkpoint con su propio calculo
    body = {k:v for k,v in last.items() if k not in ("checkpoint_hash","signature")}
    calc = sha256_hex(canon(body))
    if calc != last.get("checkpoint_hash"):
        print("FAIL checkpoint - hash de checkpoint incorrecto"); return False
    try:
        pubkey.verify(bytes.fromhex(last.get("signature","")), bytes.fromhex(last.get("checkpoint_hash","")))
    except Exception:
        print("FAIL checkpoint - firma de checkpoint invalida"); return False
    # EON 0.4: Merkle extendido, corazón. Incluye claims + ignorancia + procedencia.
    extra = []
    for fname in ["claims.jsonl", "ignorance.jsonl", "provenance.jsonl"]:
        fp = DATA / fname
        if fp.exists():
            for line in fp.read_text().splitlines():
                if line.strip():
                    extra.append(sha256_hex(line.encode("utf-8")))
    # Verifica Merkle root contra eventos actuales
    root_calc = merkle_root_local(all_hashes + extra)
    if root_calc != last.get("merkle_root"):
        print(f"FAIL checkpoint - ANCHOR_CONFLICT")
        print(f"  Merkle calculado: {root_calc}")
        print(f"  Merkle anclado:   {last.get('merkle_root')}")
        print("  Alguien reescribio el ledger despues del checkpoint, corazón.")
        return False
    if last.get("event_count") != len(all_hashes) + len(extra):
        print(f"FAIL checkpoint - event_count no coincide: anclado {last.get('event_count')} vs actual {len(all_hashes) + len(extra)}")
        return False
    print(f"PASS checkpoint - secuencia {last.get('sequence')} - Merkle root coincide - Eventos+Claims: {len(all_hashes) + len(extra)}")
    return True

def main():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    key_pub_file = Path.home() / ".eon_keys" / "key_test_only.pub"
    if not key_pub_file.exists():
        print("FAIL - no hay clave publica"); sys.exit(1)
    pubkey = Ed25519PublicKey.from_public_bytes(bytes.fromhex(key_pub_file.read_text().strip()))
    ok1, h1 = verify_file(DATA/"events.jsonl", "observed", pubkey)
    ok2, h2 = verify_file(DATA/"simulated.jsonl", "simulated", pubkey)
    if not (ok1 and ok2):
        print("VERIFICACIÓN FALLIDA - INDEPENDIENTE"); sys.exit(1)
    ok3 = verify_checkpoint(h1+h2, pubkey)
    if not ok3:
        print("VERIFICACIÓN FALLIDA - CHECKPOINT"); sys.exit(1)
    print("VERIFICACIÓN CORRECTA - INDEPENDIENTE - EON 0.2 P0")
    print("Este verificador NO importó ledger.py, corazón. Es independiente.")

if __name__=="__main__":
    main()
