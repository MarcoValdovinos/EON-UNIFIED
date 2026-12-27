# EÓN — Decisión E · Taxonomía conceptual y vocabulario — v4

Estado: BORRADOR. No aprobado. No incorporado a docs/DECISIONS.md.
Fecha: 2026-12-27.
Ubicación: DECISION-E-taxonomy-DRAFT-v4.md (raíz del repo, fuera de docs/ hasta aprobación, para evitar que una propuesta se convierta en política por presencia).
Aprobación: pendiente de Marco Antonio Rojas Valdovinos.

## Historial de versiones

- v1 · propuesta inicial. Conservada en historial de conversación.
- v2 · correcciones C-1 a C-6 (no equiparar add_event con kind, separar cuatro garantías, matizar independencia, observed como estado declarado, reorganizar preguntas, mantener fuera de docs/).
- v3 · deltas 1 a 5 (objeto exacto firmado, independencia de confianza de claves, disponibilidad no criptográfica, tres niveles de clasificación, principio transversal ajustado).
- v4 · deltas 6 a 8 (corrección C-1: kind sí existe con valor fijo, precisión esquema observado, raíz de confianza de la pubkey).

## Cambios respecto de v3

D-6 · Corrección a C-1 de v2. El campo kind existe en el esquema actual del evento, con valor fijo "claim", y está cubierto por hash y firma. La diferenciación por categorías —que add_event() acepte kind como parámetro, o que existan otros valores— es propuesta pendiente.
D-7 · Precisión sobre esquema observado. La enumeración de campos cubiertos corresponde al esquema EON-0.2-P0 actual. Un cambio de esquema redefine qué queda cubierto y exige migración (coherente con SECURITY_CONTRACT §3).
D-8 · Raíz de confianza. La dimensión "confianza de claves" no se cierra con una referencia independiente; requiere una raíz de confianza (autoridad que establece la clave correcta). En P0 esa raíz es GitHub vía HTTPS, que SECURITY_CONTRACT §1 ya declara fuera de garantía.

## 1. Capacidades

DECISIONS.md declara tres capacidades sin definirlas: conocimiento verificable, inteligencia, atribución.

- Conocimiento verificable: ledger firmado, cadena de hashes, Merkle, checkpoints, anclaje externo, verificador independiente. Única capacidad con implementación observable. Los módulos epistemic/ y temporal/ extienden estructura, no añaden garantías nuevas.
- Inteligencia: DECISIONS.md dice "después, inteligencia encima". No hay módulo que declare esa capacidad en lo inspeccionado.
- Atribución: contrato §4 distingue key_id de identidad humana. config/trusted_keys.json existe vacío. No hay definición operativa de "atribuir".

Decisión pendiente: qué significa cada capacidad cuando se la quiere usar para clasificar algo.

## 2. Taxonomía

- Observación
  Registro epistémico con status="observed". En P0 solo con key_type=TEST_ONLY. "observed" describe el estado epistemológico declarado del registro, no demuestra que el hecho observado sea verdadero. Es principio transversal.

- Fuente
  Campo "sources" del evento. SECURITY_CONTRACT §9: "EON no prueba que una fuente es confiable, solo que la fuente fue citada y con qué hash". Puede ser referencia textual, artefacto, o identificador externo.

- Artefacto
  Objeto recuperable con bytes. En NOUMENON: los .bin de EvidenceArtifactStore. En EÓN: no existe hoy categoría de artefacto.

- Artefacto derivado
  Objeto producido por proceso a partir de otros. EvidenceProvenance.transformations sugiere que NOUMENON lo contempla. EÓN no lo contempla.

- Registro epistémico / afirmación
  El esquema del evento incluye actualmente un campo kind con valor fijo "claim", cubierto por hash y firma. La diferenciación por categorías —que add_event() acepte kind como parámetro, o que existan otros valores— es una propuesta pendiente. SECURITY_CONTRACT §7 prohíbe promoción automática entre status.

Tres niveles de clasificación, que no se implican entre sí:
- Clasificación declarada: el emisor afirma que el objeto es una observación.
- Clasificación autorizada: una identidad reconocida tiene permiso para asignar esa categoría.
- Clasificación validada por reglas: los atributos del objeto satisfacen criterios formales previamente definidos.

Ninguno demuestra verdad del contenido. Una observación puede estar correctamente clasificada y ser falsa. Una fuente puede estar correctamente identificada y ser poco confiable.

## 3. Provenance

El término se usa hoy para dos cosas distintas:
- En EÓN: data/provenance.jsonl contiene grafo de dependencias entre registros epistémicos (from/depends_on). Sin firma por línea; entra al Merkle root como hash de la línea cruda. Módulo eon/provenance/graph.py.
- En NOUMENON: EvidenceProvenance es registro de origen de artefacto (evidence_id, content_sha256, source, recorded_by, captured_at, transformations). Sin persistencia en lo inspeccionado.

Propuesta provisional (no aprobada):
- claim_dependencies: relaciones entre afirmaciones o registros epistémicos. Renombrar uso actual de "provenance" en EÓN a este nombre, o a "claims_graph".
- artifact_provenance: origen, captura y transformaciones de artefacto. Reservado para NOUMENON.
- attribution: asignación de responsabilidad o procedencia atribuida a agente, siempre distinguiendo identidad declarada de identidad autenticada.

Decisión pendiente: si data/provenance.jsonl se renombra (migración) o si se mantiene y se reserva "artifact_provenance" para otro uso.

## 4. Relaciones y garantías separadas

### 4.1 Relaciones

- Fuente respalda afirmación. Hoy: campo "sources".
- Artefacto puede documentar observación. No implementado.
- Artefacto derivado procede de otros artefactos. No implementado en EÓN.
- Evento referencia afirmación y fuentes. Implementado.
- Evento puede referenciar artefacto por hash. No implementado.

### 4.2 Cuatro garantías que no se implican entre sí

| Garantía                  | Qué demuestra                                                 |
|---------------------------|---------------------------------------------------------------|
| Integridad del compromiso | El evento firmado conserva el hash declarado.                 |
| Integridad del contenido  | Los bytes recuperados coinciden con ese hash.                 |
| Disponibilidad            | El contenido continúa siendo recuperable.                     |
| Vinculación verificable   | Un verificador independiente comprueba el compromiso contra   |
|                           | los bytes recuperados.                                        |

Ninguna implica las otras tres.

La disponibilidad no es propiedad criptográfica. Depende de almacenamiento, redundancia, retención y recuperación. Un hash permite detectar que un objeto falta o cambió si existe referencia confiable; no puede recuperar bytes desaparecidos.

### 4.3 Pregunta estructural

Si un artefacto se registra como evento en EÓN:
(a) Hash del contenido dentro del statement o campo nuevo del body.
(b) Referencia textual al identificador, sin hash.
(c) Manifiesto con hashes de varios artefactos anclado como un solo evento.

La opción (a) ancla integridad del compromiso. No ancla integridad del contenido ni vinculación verificable. Para esas dos hace falta que un componente recalcule el hash sobre los bytes recuperables sin delegar en el sistema auditado.

## 5. Garantías de EÓN P0

### 5.1 Independencias

| Dimensión                          | Estado en EÓN P0                       |
|------------------------------------|----------------------------------------|
| Independencia de implementación    | Sí: verifier/independent.py no importa ledger, merkle ni checkpoints del escritor; implementa su propia canonicalización, merkle_root, lectura. |
| Independencia de datos             | Parcial: lee DATA/ que produjo el escritor. |
| Independencia de confianza de claves | No: usa ~/.eon_keys/key_test_only.pub (misma clave que firmó). Compartir la clave pública no es la debilidad; un verificador debe conocer alguna clave de confianza. La debilidad es que la autenticidad de esa clave no se establece desde una referencia separada del entorno del escritor. |
| Independencia del anclaje          | No: lee DATA/checkpoints local; no consulta EON-ANCHORS ni GitHub. |
| Independencia operacional          | No: mismo dispositivo, mismo usuario, mismo entorno. |

La dimensión "confianza de claves" no se cierra solo con una referencia independiente. Requiere una raíz de confianza: autoridad que establece cuál es la clave correcta y cómo se protege esa autoridad contra sustitución. En P0, la raíz sería GitHub vía HTTPS + cuenta del fundador; pero SECURITY_CONTRACT §1 declara el compromiso de GitHub fuera de garantía P0, así que la raíz de confianza de la pubkey no puede ser más fuerte que la garantía que P0 ofrece. Un anclaje que sí cerraría la dimensión requeriría el "segundo servidor con admin diferente" ya mencionado en §6 del contrato como parte del Nivel 2.

### 5.2 Lo que EÓN P0 acredita hoy (con evidencia)

- Integridad del compromiso: SHA-256 sobre la canonicalización JSON del cuerpo del evento (sort_keys=True, separators=(",",":"), ensure_ascii=False), excluyendo event_hash y signature. Firma Ed25519 sobre los 32 bytes del digest resultante (bytes.fromhex(h)), no sobre el hex UTF-8. Campos cubiertos: schema, id, declared_at, kind, status, namespace, statement, sources, previous_hash, key_id, key_type. Campos no cubiertos: event_hash (derivado), signature (no puede cubrirse a sí misma).
- Integridad del compromiso a nivel agregado: Merkle root + firma del checkpoint.
- Coherencia del Merkle root contra hashes actuales de events + claims + ignorance + provenance (verificador).
- Separación de namespaces: simulated no se mezcla con observed.
- key_type == TEST_ONLY.
- Anclaje externo operativo: EON-ANCHORS pusheado a GitHub, HEAD == origin/main.
- Independencia de implementación del verificador.

La enumeración de campos cubiertos corresponde al esquema EON-0.2-P0 observado en el código. Un cambio de esquema redefine qué queda cubierto y exige migración (coherente con SECURITY_CONTRACT §3).

### 5.3 Lo que EÓN P0 no acredita hoy (confirmado por código)

- Verificación de cadena completa de checkpoints en el verificador (solo lee último).
- Comparación con anclaje externo en el verificador (solo DATA/checkpoints local).
- Cross-check de pubkey contra EON-ANCHORS/KEY-TEST-001.pub.
- Consulta a trusted_keys.json en verificación.
- Detección de reescritura + re-firma con clave aceptada.
- Integridad del contenido de artefacto recuperable.
- Disponibilidad de artefacto en el tiempo.
- Vinculación verificable entre evento y bytes.
- Independencia de claves, anclaje, operacional (ver 5.1).

### 5.4 Fuera de garantía

Según SECURITY_CONTRACT §1:
- Atacante que controla claves + anclaje + entorno de verificación.
- Acceso físico total al dispositivo.
- Compromiso de GitHub como plataforma.

Propuesta: mantener alcance P0 sin ampliarlo. Cubrir el compromiso simultáneo merece nivel P1 con modelo de amenaza, mecanismos y pruebas propios.

## 6. Regla de aceptación

Ningún artefacto entra en EÓN hasta que se pueda definir:
(a) qué representa en la taxonomía,
(b) qué relación tiene con las afirmaciones y fuentes existentes,
(c) qué garantía concreta de §4.2 se pretende conservar,
(d) qué componente verifica la vinculación entre el evento anclado y los bytes recuperables, sin delegar en el sistema auditado,
(e) quién tiene autoridad para declarar que el artefacto pertenece a la categoría asignada, y bajo qué regla verificable.

Esta regla precede al contrato EÓN–NOUMENON.

## 7. Preguntas abiertas

### Bloque I — Fundamentos semánticos (primero)

1. Definición operativa de conocimiento verificable, inteligencia y atribución.
2. Relación entre artefacto y fuente: ¿disjuntas, o puede un artefacto ser fuente?
3. Tratamiento de artefactos derivados: ¿evidencia de qué, con qué status epistémico?
4. Significado canónico de "provenance": ¿grafo de dependencias o procedencia de artefactos? ¿renombramiento o coexistencia?
5. Relación entre "atribución" (capacidad) y "attribution" (término propuesto).
6. Autoridad de clasificación: ¿quien registra un archivo puede declararlo observation/source/derived_artifact? ¿o requiere regla verificable, identidad autorizada o relación previamente registrada?

### Bloque II — Garantías y arquitectura

7. Componente que verifica vinculación evento ↔ bytes sin delegar en el sistema auditado.
8. Alcance P0 (mantener) y posible P1 (compromiso simultáneo de clave, anclaje y verificador).

### Bloque III — Gobierno documental

9. Ubicación y aprobación formal de la Decisión E: ¿se incorpora a docs/DECISIONS.md o se mantiene en raíz hasta aprobación? ¿procedimiento de revisión y quién aprueba?

Los bloques son secuenciales. Sin resolver I no tiene sentido decidir II; II precede a III porque la ubicación documental depende del contenido aprobado.

## 8. Lo que esta decisión no hace

- No modifica código.
- No aprueba opción C ni ninguna otra.
- No define formato del contrato EÓN–NOUMENON.
- No resuelve gaps del verificador de EÓN (H-1, H-2, H-3, H-5).
- No amplía garantías de SECURITY_CONTRACT §1.
- No sustituye aprobación de Marco Antonio Rojas Valdovinos.
- No se incorpora a docs/DECISIONS.md hasta aprobación explícita.

## 9. Principio transversal

Un sistema no convierte un archivo en evidencia confiable simplemente porque almacene su hash. Tiene que conservar una relación verificable entre el objeto, su origen, las afirmaciones que sostiene cuando existan, y las garantías que promete. No todos los artefactos sostienen una afirmación: algunos son objetos registrados sin relación epistémica todavía. La relación debe conservarse cuando existe, no inventarse para satisfacer una taxonomía.
