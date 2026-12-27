# EON 0.2 P0 - CONTRATO DE SEGURIDAD
# SYCRO-VALDOVINOS / ARKHE ZERO / EON
# Fundador: Marco Antonio Rojas Valdovinos - marco.a.rojas.v@hotmail.com
# Estado: APROBADO - Nivel 0 Laboratorio
# Regla fundacional: EON demuestra integridad criptografica, documenta procedencia y conserva incertidumbre. Nunca convierte una firma en verdad ni una observacion declarada en un hecho verificado.

## 1. Modelo de amenaza P0
No nos defendemos de todos los adversarios desde el primer dia.
P0 cubre:
- Edicion de eventos -> Hash SHA-256 + firma Ed25519
- Reescritura completa del ledger -> Checkpoint Merkle externo en GitHub
- Alteracion de firmas -> Ed25519, verificacion con biblioteca reconocida
- Promocion ilegal de estados -> Reglas verificadas, sin promocion automatica
- Mezcla de simulaciones -> Namespaces separados, simulated nunca en observed
- Perdida de archivos -> Copias y checkpoints externos
- Robo de clave de laboratorio -> Cifrado local y revocacion

Fuera de garantia P0:
- Atacante que controla a la vez claves, repo de anclaje y entorno de verificacion.
- Atacante con acceso fisico total al dispositivo y a la contrasena.
- Compromiso de GitHub como plataforma. GitHub es primer anclaje, no garantia absoluta de inmutabilidad.

## 2. Arquitectura de tres niveles
### Nivel 0 - LABORATORIO - Implementar ahora
- Ed25519 con clave cifrada localmente, fuera del repo.
- key_type: TEST_ONLY en cada evento. Nunca decir que es produccion.
- Anclaje externo: GitHub, repo EON-ANCHORS separado de EON-UNIFIED.
- Verificador independiente.
- Pruebas E01-E08.
- Objetivo: probar que el flujo funciona y que detectamos manipulacion.

### Nivel 1 - ANDROID - Segunda etapa
- Android Keystore.
- StrongBox cuando este disponible. No asumir que existe. Verificar capacidades antes.
- Clave no exportable.
- Advertencia: Android Keystore no garantiza Ed25519 en todos los dispositivos. No cambiaremos silenciosamente de algoritmo. Verificaremos capacidades antes de seleccionar perfil criptografico.
- Si el dispositivo no soporta Ed25519 en Keystore, se mantiene Nivel 0 y se documenta, no se inventa soporte.

### Nivel 2 - HARDWARE EXTERNO - Produccion futura
- YubiKey, Nitrokey u otro dispositivo compatible.
- Registro de claves.
- Revocacion y rotacion.
- Segundo servidor de anclaje, con admin diferente al de GitHub.
- Solo cuando el modelo de amenaza lo justifique y Nivel 0 y Nivel 1 ya pasen pruebas.

## 3. Politica criptografica
- Hash: SHA-256. Serializacion canonica JSON con sort_keys, separadores (",",":"), ensure_ascii=False. Formato congelado en EON-0.2. Cambiar formato exige migracion.
- Firma: Ed25519, RFC 8032. Biblioteca reconocida: cryptography en Python. No reimplementar Ed25519 a mano.
- Clave privada: nunca en repo, nunca en ledger.py, nunca en WhatsApp, nunca en logs.
- Cada evento lleva: event_hash, key_id, signature, key_type.
- Checkpoint: raiz Merkle + numero de secuencia + hash del checkpoint anterior + firma del checkpoint.

## 4. Identidad - key_id NO es identidad humana
- Ed25519 prueba que se firmo con una clave privada determinada. No prueba que una persona concreta firmo.
- Vinculacion requiere registro aparte: config/trusted_keys.json
- Cada entrada en trusted_keys.json debe tener:
    - key_id
    - huella de clave publica (SHA-256 de la clave publica)
    - persona declarada
    - metodo de vinculacion: en persona / video / firma en GitHub / folio
    - quien aprobo la vinculacion y cuando
    - estado: verificada / no_verificada / revocada
- Sin vinculacion verificada, la clave es no_verificada aunque firme bien.
- 51/49 es politica de colaboracion documentada, no titularidad legal, no prueba de autoria real.

## 5. Revocacion y recuperacion
- Revocacion de claves: un evento de revocacion firmado, con motivo, fecha, y key_id revocado.
- Rotacion: nueva clave autorizada mediante procedimiento explicito, con firma de la clave anterior si esta disponible, o con procedimiento de recuperacion aprobado por humano.
- Registro historico de revocaciones: nunca se borra. Las revocaciones quedan en el ledger.
- Si se pierde la clave, no se recupera la clave. Se revoca y se crea una nueva. La historia anterior sigue verificable con la clave vieja.
- Si se pierde YubiKey en Nivel 2, se publica revocacion en checkpoint y se migra raiz a nueva clave.

## 6. Politica de checkpoints y anclaje
- Repo EON-ANCHORS, separado de EON-UNIFIED, con permisos administrativos independientes y proteccion contra modificaciones.
- Cada checkpoint se publica en EON-ANCHORS con recibo verificable: commit hash, fecha, firma.
- Verificador debe comparar raiz local con raiz anclada. Si difieren, FAIL.
- Si GitHub y segundo servidor (Nivel 2) discrepan, verificador dice ANCHOR_CONFLICT, nunca elige solo en silencio.
- GitHub es primer anclaje, no garantia absoluta.

## 7. Separacion epistemologica
- Namespaces separados: observed, hypothesis, simulated, unknown, disputed.
- simulated vive en namespace propio, nunca en ledger de observaciones.
- Prohibicion de promociones automaticas. Pasar de hypothesis a observed exige evidencia + regla explicita + firma humana.
- Un evento simulated usado como evidencia para un observed debe ser rechazado.
- EON conserva contradicciones. Si hay evidencia a favor y en contra, estado = contradictory. No se borra ninguna.

## 8. Requisitos del verificador independiente
- Archivo: verifier/independent.py. No importa core/ledger.py, ni integrity/hashing.py del escritor.
- Implementa sus propias comprobaciones de protocolo, lectura de ledger y reglas de validacion.
- Usa biblioteca criptografica reconocida (cryptography) para verificar Ed25519. Independencia esta en codigo de protocolo, no en reinventar criptografia.
- Debe poder correr sin ledger.py. Si borras ledger.py, el verificador sigue verificando.
- Resultado solo: PASS / FAIL / ANCHOR_CONFLICT. Nada de probablemente bien.
- Debe verificar: cadena de hashes, firmas, Merkle, checkpoints, namespaces, revocaciones.

## 9. Limites de las garantias
- EON prueba integridad, no verdad. Un registro integro puede contener una afirmacion falsa.
- recorded_at es hora declarada por dispositivo, no confiable. Se guarda como declared_at, no como prueba temporal.
- EON no prueba cuando ocurrio algo, solo que el registro no cambio desde que se anclo.
- EON no prueba que una fuente es confiable, solo que la fuente fue citada y con que hash.
- Si el atacante controla claves + anclaje + verificador, EON no puede detectarlo en P0. Eso queda fuera de garantia y debe decirse asi.
- Ningun modulo puede convertir hipotesis en hecho sin evidencia verificable y regla explicita.

## 10. Orden de construccion P0
1. docs/SECURITY_CONTRACT.md - Este documento, primero.
2. eon/core/canonical.py
3. eon/core/identity.py
4. eon/signing/interface.py
5. eon/core/ledger.py - Solo despues de 1-4.
6. eon/integrity/merkle.py
7. eon/integrity/checkpoints.py
8. eon/verifier/independent.py
9. tests/ E01-E08

## 11. Aprobacion
Aprobado por: Marco Antonio Rojas Valdovinos, fundador, 51% humano.
Fecha: 2026-12-21
Dispositivo disponible: Android, modelo exacto por confirmar. No asumir StrongBox.
Nivel inicial: Nivel 0 TEST_ONLY, con compatibilidad disenada para migrar a Android y a hardware.
