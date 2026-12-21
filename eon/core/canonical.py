import json
# EON 0.2 P0 - Canonicalizacion congelada. No cambiar sin migracion.
# Regla: sort_keys=True, separadores (",",":"), ensure_ascii=False
def canonical_bytes(data: dict) -> bytes:
    return json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
def canonical_str(data: dict) -> str:
    return canonical_bytes(data).decode("utf-8")
