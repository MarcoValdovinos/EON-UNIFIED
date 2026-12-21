# EON 0.2 P0 - Interfaz de firma. Python nunca recibe clave privada en Nivel 1 y 2.
# Nivel 0 TEST_ONLY: firma con clave cifrada local, marcada TEST_ONLY.
# Nivel 1 ANDROID: pide a Keystore que firme, Python solo recibe firma.
# Nivel 2 HARDWARE: pide a YubiKey que firme, Python solo recibe firma.
# Hoy implementamos solo la interfaz, no la firma real. La firma real va en ledger.py paso siguiente.
class Signer:
    def __init__(self, key_id: str, key_type: str):
        assert key_type in ("TEST_ONLY", "ANDROID", "HARDWARE"), "key_type no permitido"
        self.key_id = key_id
        self.key_type = key_type
    def sign(self, data_hash_hex: str) -> str:
        raise NotImplementedError("Cada nivel implementa su propio sign(). Nivel 0 lo implementa en ledger.py con TEST_ONLY marcado.")
    def get_key_id(self) -> str:
        return self.key_id
    def get_key_type(self) -> str:
        return self.key_type
