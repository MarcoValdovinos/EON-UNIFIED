# EON 0.2 P0 - Evidence & Ontological Network
Fundador: Marco Antonio Rojas Valdovinos - marco.a.rojas.v@hotmail.com
Estado: Nivel 0 Laboratorio - TEST_ONLY - No es producción.
Regla fundacional: EON demuestra integridad criptográfica, documenta procedencia y conserva incertidumbre. Nunca convierte una firma en verdad ni una observación declarada en un hecho verificado.
## Qué es
- Ledger con firma Ed25519 TEST_ONLY
- Namespaces separados: observed / hypothesis / simulated / unknown / disputed
- Merkle + Checkpoint firmado
- Verificador independiente que NO importa ledger.py
- Anclaje externo: https://github.com/MarcoValdovinos/EON-ANCHORS
## Cómo verificar
export EON_PASS="eon1234"
python3 -m eon.verifier.independent
python3 -m pytest tests/test_e01_e08.py -v
## Qué NO es
- No es blockchain. No es IA que predice futuro. No prueba verdad.
- TEST_ONLY no es hardware. Nivel 1 Android y Nivel 2 YubiKey son futuros.
- key_id NO es identidad humana. Ver docs/SECURITY_CONTRACT.md
## Estructura
- docs/SECURITY_CONTRACT.md - Contrato P0 aprobado
- eon/core/ - canonical, identity, ledger
- eon/integrity/ - merkle, checkpoints
- eon/signing/ - interface para migrar a Android / Hardware
- eon/verifier/ - independiente
- tests/ - E01-E08
