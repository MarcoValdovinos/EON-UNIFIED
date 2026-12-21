# EON 0.2 P0 - Pruebas E01-E08. No confían en ledger.py. Usan verificador independiente.
import json, subprocess, shutil, os
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
def run_verifier():
    r = subprocess.run(["python3","-m","eon.verifier.independent"], cwd=BASE, capture_output=True, text=True, env={**os.environ, "EON_PASS":"eon1234"})
    return r.returncode, r.stdout + r.stderr
def test_e01_tamper_detected():
    # E01: Cambiar 1 letra debe dar FAIL
    orig = (DATA/"events.jsonl").read_text()
    try:
        mod = orig.replace("100 grados","101 grados")
        assert mod != orig
        (DATA/"events.jsonl").write_text(mod)
        code,_ = run_verifier()
        assert code != 0, "E01 FAIL: manipulacion no detectada"
    finally:
        (DATA/"events.jsonl").write_text(orig)
    code,_ = run_verifier()
    assert code == 0, "E01 FAIL: no se restauró"
def test_e02_simulated_not_in_observed():
    # E02: simulated nunca en events.jsonl
    for line in (DATA/"events.jsonl").read_text().splitlines():
        if line.strip():
            ev = json.loads(line)
            assert ev["namespace"] != "simulated", "E02 FAIL: simulated mezclado"
def test_e03_checkpoint_matches():
    # E03: Merkle root debe coincidir con checkpoint 1
    code, out = run_verifier()
    assert code == 0, f"E03 FAIL: {out}"
    assert "PASS checkpoint" in out
def test_e04_key_type_test_only():
    # E04: Todos TEST_ONLY, ninguno dice HARDWARE sin serlo
    for name in ["events.jsonl","simulated.jsonl"]:
        for line in (DATA/name).read_text().splitlines():
            if line.strip():
                ev = json.loads(line)
                assert ev["key_type"]=="TEST_ONLY", "E04 FAIL: key_type no TEST_ONLY"
def test_e05_no_private_key_in_repo():
    # E05: Nunca .pem en repo
    for p in BASE.rglob("*.pem"):
        assert False, f"E05 FAIL: clave privada en repo: {p}"
def test_e06_verifier_does_not_import_ledger():
    # E06: Verificador independiente no importa ledger.py
    txt = (BASE/"eon/verifier/independent.py").read_text()
    assert "from eon.core.ledger" not in txt and "import eon.core.ledger" not in txt, "E06 FAIL: verificador importa ledger"
    assert "from eon.integrity" not in txt, "E06 FAIL: verificador importa integrity del escritor"
