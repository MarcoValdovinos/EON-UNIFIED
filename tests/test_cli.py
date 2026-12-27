from eon.cli import main
def test_cli_help(capsys):
    try:
        main(["--help"])
    except SystemExit as e:
        assert e.code == 0
def test_cli_claim_list(capsys):
    assert main(["claim", "--list"]) == 0
    out = capsys.readouterr().out
    assert "CLAIM-001" in out
    assert "contradictorio" in out
def test_cli_checkpoint_no_silent():
    import pathlib
    before = set(p.name for p in pathlib.Path("data/checkpoints").glob("*.json"))
    assert main(["checkpoint"]) == 0
    after = set(p.name for p in pathlib.Path("data/checkpoints").glob("*.json"))
    assert before == after, "EON 0.5 FAIL: checkpoint creado silenciosamente."
    assert "checkpoint-0005.json" not in after
def test_cli_checkpoint_confirm_does_not_create_yet():
    import pathlib
    before = set(p.name for p in pathlib.Path("data/checkpoints").glob("*.json"))
    assert main(["checkpoint", "--confirm"]) == 0
    after = set(p.name for p in pathlib.Path("data/checkpoints").glob("*.json"))
    assert before == after, "EON 0.5 FAIL: --confirm creo archivo"
    assert "checkpoint-0005.json" not in after

def test_cli_verify(capfd):
    assert main(["verify"]) == 0
    out = capfd.readouterr().out
    assert "PASS checkpoint" in out
    assert "VERIFICACIÓN CORRECTA" in out

def test_verifier_independence_ast():
    import ast
    from pathlib import Path
    src = Path("eon/verifier/independent.py").read_text()
    tree = ast.parse(src)
    banned_prefixes = ("eon.core", "eon.integrity", "eon.epistemic", "eon.temporal", "eon.provenance", "eon.cli")
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                found.add(a.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                found.add(node.module)
    bad = {f for f in found if f.startswith(banned_prefixes) or "ledger" in f or "merkle" in f or "checkpoints" in f}
    assert not bad, f"Verificador importa modulo prohibido: {bad}"

def test_verifier_independence_ast():
    import ast
    from pathlib import Path
    src = Path("eon/verifier/independent.py").read_text()
    tree = ast.parse(src)
    banned_prefixes = ("eon.core", "eon.integrity", "eon.epistemic", "eon.temporal", "eon.provenance", "eon.cli")
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                found.add(a.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                found.add(node.module)
    bad = {f for f in found if f.startswith(banned_prefixes) or "ledger" in f or "merkle" in f or "checkpoints" in f}
    assert not bad, f"Verificador importa modulo prohibido: {bad}"

def test_verifier_independence_ast():
    import ast
    from pathlib import Path
    src = Path("eon/verifier/independent.py").read_text()
    tree = ast.parse(src)
    banned_prefixes = ("eon.core", "eon.integrity", "eon.epistemic", "eon.temporal", "eon.provenance", "eon.cli")
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                found.add(a.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                found.add(node.module)
    bad = {f for f in found if f.startswith(banned_prefixes) or "ledger" in f or "merkle" in f or "checkpoints" in f}
    assert not bad, f"Verificador importa modulo prohibido: {bad}"
