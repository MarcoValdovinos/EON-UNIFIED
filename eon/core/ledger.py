import argparse, hashlib, json, os, getpass
from pathlib import Path
from datetime import datetime, timezone
from eon.core.canonical import canonical_bytes

BASE = Path(__file__).resolve().parent.parent.parent
# DATA en EON-UNIFIED/data
DATA = BASE / "data"
DB = DATA / "events.jsonl"
KEY_DIR = Path.home() / ".eon_keys"
PRIV_FILE = KEY_DIR / "key_test_only.pem"
PUB_FILE = KEY_DIR / "key_test_only.pub"
GENESIS = "0"*64
STATUSES = {"observed","hypothesis","unknown","disputed","simulated"}
# Namespaces separados, corazon. simulated nunca en observed.
NAMESPACES = {"observed": "events.jsonl", "hypothesis": "events.jsonl", "unknown": "events.jsonl", "disputed": "events.jsonl", "simulated": "simulated.jsonl"}

def get_db_for(status):
    if status == "simulated":
        return DATA / "simulated.jsonl"
    return DATA / "events.jsonl"

def load_crypto():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
    from cryptography.hazmat.primitives import serialization
    return Ed25519PrivateKey, Ed25519PublicKey, serialization

def gen_key(password: str):
    Ed25519PrivateKey, _, serialization = load_crypto()
    KEY_DIR.mkdir(parents=True, exist_ok=True)
    priv = Ed25519PrivateKey.generate()
    priv_pem = priv.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.BestAvailableEncryption(password.encode()))
    pub = priv.public_key()
    pub_hex = pub.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw).hex()
    PRIV_FILE.write_bytes(priv_pem)
    PUB_FILE.write_text(pub_hex)
    os.chmod(PRIV_FILE, 0o600)
    print("Clave TEST_ONLY creada, corazón. NUNCA la subas a GitHub.")
    print("key_id: KEY-TEST-001")
    print("pubkey:", pub_hex)
    print("fingerprint:", hashlib.sha256(bytes.fromhex(pub_hex)).hexdigest())
    print("Archivo privado:", PRIV_FILE, " - Fuera del repo, corazón.")

def load_priv(password: str):
    Ed25519PrivateKey, _, serialization = load_crypto()
    if not PRIV_FILE.exists():
        raise SystemExit("No hay clave. Corre: python -m eon.core.ledger gen-key")
    priv_pem = PRIV_FILE.read_bytes()
    return serialization.load_pem_private_key(priv_pem, password=password.encode())

def load_pub():
    _, Ed25519PublicKey, _ = load_crypto()
    if not PUB_FILE.exists():
        raise SystemExit("No hay clave publica.")
    return Ed25519PublicKey.from_public_bytes(bytes.fromhex(PUB_FILE.read_text().strip()))

def read_events(db_path):
    DATA.mkdir(parents=True, exist_ok=True)
    if not db_path.exists(): return []
    evs=[]
    with db_path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip(): evs.append(json.loads(line))
    return evs

def add_event(statement, status, sources, password):
    if status not in STATUSES:
        raise SystemExit("Estado no permitido")
    db_path = get_db_for(status)
    events = read_events(db_path)
    previous = events[-1]["event_hash"] if events else GENESIS
    priv = load_priv(password)
    # Cuerpo sin hash ni firma
    body = {
        "schema": "EON-0.2-P0",
        "id": __import__("uuid").uuid4().hex[:12],
        "declared_at": datetime.now(timezone.utc).isoformat() + " [DECLARED, NO CONFIABLE]",
        "kind": "claim",
        "status": status,
        "namespace": "simulated" if status=="simulated" else "observed",
        "statement": statement,
        "sources": sources,
        "previous_hash": previous,
        "key_id": "KEY-TEST-001",
        "key_type": "TEST_ONLY",
    }
    h = hashlib.sha256(canonical_bytes(body)).hexdigest()
    body["event_hash"] = h
    # Firma Ed25519 sobre el hash, corazon. Python firma con clave TEST_ONLY local, marcada TEST_ONLY.
    sig = priv.sign(bytes.fromhex(h))
    body["signature"] = sig.hex()
    with db_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(body, ensure_ascii=False, sort_keys=True)+"\n")
    print("Registro creado, corazón. TEST_ONLY, no es producción.")
    print("ID:", body["id"], "Estado:", status, "Namespace:", body["namespace"])
    print("Hash:", h)
    print("Firma:", body["signature"][:32]+"...")

def verify_db(db_path, label):
    _, _, _ = load_crypto()
    pub = load_pub()
    events = read_events(db_path)
    previous = GENESIS
    for idx, ev in enumerate(events):
        if ev.get("previous_hash") != previous:
            print(f"FAIL {label} - cadena rota en {idx}"); return False
        if ev.get("key_type") != "TEST_ONLY":
            print(f"FAIL {label} - key_type no es TEST_ONLY en {idx}"); return False
        sig = ev.get("signature"); h = ev.get("event_hash")
        body = {k:v for k,v in ev.items() if k not in ("event_hash","signature")}
        calc = hashlib.sha256(canonical_bytes(body)).hexdigest()
        if calc != h:
            print(f"FAIL {label} - hash incorrecto en {idx}"); return False
        try:
            pub.verify(bytes.fromhex(sig), bytes.fromhex(h))
        except Exception:
            print(f"FAIL {label} - firma invalida en {idx}"); return False
        previous = h
    print(f"PASS {label} - Eventos: {len(events)} - Hash final: {previous[:16]}...")
    return True

def verify_all():
    ok1 = verify_db(DATA/"events.jsonl", "observed/hypothesis/unknown/disputed")
    ok2 = verify_db(DATA/"simulated.jsonl", "simulated")
    if ok1 and ok2:
        print("VERIFICACIÓN CORRECTA - EON 0.2 P0")
        return True
    print("VERIFICACIÓN FALLIDA")
    return False

def show():
    for p in [DATA/"events.jsonl", DATA/"simulated.jsonl"]:
        print("=== Archivo:", p.name, "===")
        for e in read_events(p):
            print("-", e["id"], e["status"], e["namespace"], e["key_type"], e["statement"][:60])

def main():
    parser = argparse.ArgumentParser(description="EON 0.2 P0 Ledger TEST_ONLY")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("gen-key")
    a = sub.add_parser("add"); a.add_argument("statement"); a.add_argument("--status", default="hypothesis", choices=sorted(STATUSES)); a.add_argument("--source", action="append", default=[])
    sub.add_parser("verify"); sub.add_parser("show")
    args = parser.parse_args()
    if args.cmd=="gen-key":
        pw = os.environ.get("EON_PASS", "eon1234")
        pw2 = pw
        if pw!=pw2: raise SystemExit("No coinciden")
        gen_key(pw)
    elif args.cmd=="add":
        pw = os.environ.get("EON_PASS", "eon1234")
        add_event(args.statement, args.status, args.source, pw)
    elif args.cmd=="verify":
        if not verify_all(): raise SystemExit(1)
    elif args.cmd=="show":
        show()
if __name__=="__main__": main()
