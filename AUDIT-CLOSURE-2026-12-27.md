# Auditoría técnica · Cierre · 2026-12-27

Estado: informe de cierre. No es decisión arquitectónica.
Alcance: NOUMENON BUILD-0016 (commit 9f1f921, más commit
50df1af que preserva logs), EON-UNIFIED commit 5139c60 (rama
feature/eon-0.5-cli) más commit 8fcdf65 (cosmético).
Método: inspección de código, ejecución de suites con captura
de exit code y hash de log.

## Resumen

NOUMENON · almacén de bytes VERIFIED (alcance acotado).
NOUMENON · concurrencia REJECT_ON_CONFLICT VERIFIED.
NOUMENON · capa de evidencia AUSENTE en lo inspeccionado.
EÓN · mecanismos de firma, Merkle, checkpoint y anclaje
      externo operativo VERIFIED.
EÓN · verificador independiente de protocolo VERIFIED.
EÓN · verificación de cadena, anclaje y pubkey AUSENTES
      en código (H-1, H-2, H-3, H-5).
Contrato EÓN–NOUMENON AUSENTE.
Decisión E (taxonomía) PENDIENTE de aprobación humana.

## Evidencia de ejecución

NOUMENON · pytest:
  LOG .audit_logs/pytest_20261227_010023.log
  Commit que lo preserva: 50df1af
  Resultado: 137 passed, 6 subtests, 2.34s.

NOUMENON · concurrencia:
  LOG .audit_logs/concurrency_20261227_010030.log
  SHA-256 94d00952112a65a4eeb0aa641351cd0a33b7e4e1db464269b7d8ad4a1aa4a80b
  Resultado: 1 test OK, 0.663s.

EÓN · suite:
  25 passed, 1.21s (sesión 2026-12-27).

EÓN · verificador independiente:
  PASS observed - Eventos: 3
  PASS simulated - Eventos: 1
  PASS checkpoint - secuencia 4 - Merkle root coincide - Eventos+Claims: 10
  EXIT=0.

## Hallazgos abiertos (H-1 a H-5)

H-1 · Verificador no valida cadena completa de checkpoints.
      Lee solo el último. La cadena previous_checkpoint_hash
      existe en datos (confirmado manual) pero el verificador
      no la ejerce.
H-2 · Verificador no compara con EON-ANCHORS.
      Lee DATA/checkpoints local. Comparación declarada en
      SECURITY_CONTRACT §6 y ausente en código.
H-3 · Verificador no cross-checkea pubkey contra
      EON-ANCHORS/KEY-TEST-001.pub.
H-5 · Verificador no consulta config/trusted_keys.json
      (archivo existe vacío). Solo eon/core/identity.py
      lo referencia.

## Gaps de reproducibilidad

cryptography @ file:///home/builder/.termux-build/...
  en pip freeze de NOUMENON. Un auditor externo no puede
  reinstalar desde PyPI sin el árbol de Termux. Tres vías:
  fijar versión PyPI, documentar compilación de Termux, o
  declarar limitación en el alcance.

## Hallazgos de arquitectura (no bloqueantes)

Vocabulario "provenance" colisiona entre EÓN (grafo de
dependencias entre claims) y NOUMENON (procedencia de
artefacto). La Decisión E propone renombrar.

Artefacto NOUMENON no tiene taxonomía en EÓN. La Decisión E
define taxonomía provisional (observation, source, artifact,
derived, claim) pendiente de aprobación.

Vínculo entre evento anclado y bytes recuperables no está
verificado por ningún componente actualmente. Decisión E
pregunta qué componente lo haría.

## Referencias

docs/DECISIONS.md (EÓN)
docs/SECURITY_CONTRACT.md (EÓN)
DECISION-E-taxonomy-DRAFT-v4.md (propuesta pendiente)
.audit_logs/ (NOUMENON)

## Estado de la decisión

Aprobación: pendiente, Marco Antonio Rojas Valdovinos.
Bloque I (semántica): pendiente.
Bloque II (garantías y arquitectura): pendiente.
Bloque III (gobierno documental): pendiente.
Contrato EÓN–NOUMENON: no redactar hasta aprobar bloque I.
Implementación: sin autorización.
