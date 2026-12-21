import hashlib, json
from pathlib import Path
# EON 0.2 P0 - Identidad: key_id NO es identidad humana.
# Solo registra vinculacion, no prueba persona.
# Archivo: config/trusted_keys.json - Nunca lleva clave privada.
def fingerprint_pubkey(pubkey_hex: str) -> str:
    return hashlib.sha256(bytes.fromhex(pubkey_hex)).hexdigest()
def load_trusted_keys(path="config/trusted_keys.json"):
    p = Path(path)
    if not p.exists():
        return {"keys": []}
    return json.loads(p.read_text(encoding="utf-8"))
def get_key_status(trusted: dict, key_id: str) -> str:
    for k in trusted.get("keys", []):
        if k.get("key_id") == key_id:
            return k.get("status", "no_verificada")
    return "desconocida"
