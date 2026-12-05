> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Integración de Arteaga con Gaytán y Fabián

> Corte vigente: [integración del PR #6, 143 pruebas aprobadas](INTEGRACION_PR6_2026-11-29.md). El directorio, las habilitaciones por curso y la descarga PDF ya están conectados. Siguen por confirmar quién mantiene las habilitaciones, qué ocurre con los grupos existentes al revocar la habilitación de su docente y la revisión del diseño de constancia por Verónica.

## Fuentes y conservación

Se conservó el trabajo anterior en commits y se creó una copia de trabajo desde la rama remota de Arteaga. La base develop comprobada fue `5d8dd8f8d0994bcea13020b5df6560123e2931ee`. Se incorporaron la rama de Gaytán del PR #3 (`9f5d1e6ed40f6ea2288cf38e970029379acd4e73`) y las correcciones de Fabián (`627df58`, rama feature/grupos-fabian). La propuesta se publica en la rama de Arteaga mediante el PR #4, con ambos trabajos como dependencias identificadas.

## Funcionamiento conectado

- La pantalla de grupos de Gaytán consulta `teacher_courses.list_enabled` en la base compartida. Se retiró de esa pantalla el uso de RAI_TEACHER_COURSES. La cuenta activa y la habilitación del curso son condiciones independientes.
- El backend de Fabián comprueba el par curso/docente persistido dentro de la transacción de creación, aunque un callback devuelva True. Un callback adicional solo puede restringir.
- `enrollments.reserve` conserva la validación de Fabián que comprueba existencia, perfil estudiante y estado activo antes de cambiar reserva, pago, eventos o cupo. El directorio de Arteaga permite consultar los mismos usuarios activos, sin exponer credenciales.
- El directorio y el backend de grupos comparten `app.teacher_courses`. El mantenimiento autorizado desde la pantalla de Arteaga escribe ese mismo registro y su historial.
- La descarga de constancias mantiene el diseño propuesto de Gaytán con las comprobaciones de Arteaga. La generación diferida revalida token, ámbito, folio, invalidación y elegibilidad al solicitar el PDF. La descarga no emite folios. Se mantienen la emisión idempotente y la sustitución vinculada.

## Esquema compatible

La tabla compartida conserva course_id, teacher_id, enabled_at, enabled, changed_by y changed_at. La clave sigue siendo curso/docente.

La inicialización admite el formato de Fabián con enabled_at y el de Arteaga con enabled/changed_by/changed_at. Las relaciones explícitas antiguas de Fabián conservan su fecha y se interpretan como habilitaciones existentes; no se habilitan docentes únicamente por tener cuenta activa. Las revocaciones y los usuarios/fechas que ya registró Arteaga se conservan. En registros históricos de Fabián sin autor se mantiene changed_by nulo, sin atribuirlos a una persona. Las operaciones de aprovisionamiento confiable se identifican técnicamente como server-provisioning.

`teacher_courses.enable`, `is_enabled` y `list_enabled` conservan el contrato de Fabián. `set_enabled` admite revocación e historial; la capa de directorio aplica el permiso propuesto de Dirección antes de invocarlo. El aprovisionamiento de demostración no reactiva una habilitación que ya figure revocada.

## Pruebas ejecutadas

Comando desde la raíz:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Corte histórico de integración: **138 ejecutadas, 138 aprobadas, cero fallidas y cero omitidas**. Evidencia completa en `docs/evidencias/arteaga_pdf/integracion_pr3_fabian_2026-11-29.txt`. Los cortes anteriores de 96, 114, 134 y 137 corresponden a etapas anteriores y no se suman.

Se ejecutó un nuevo recorrido de pantalla con cuentas autenticadas: Coordinación crea un grupo con un docente del registro compartido, Dirección fija el precio, Coordinación confirma la apertura y un estudiante existente activo solicita su reserva en ese mismo grupo. Las aserciones comprueban estado de grupo, par curso/docente, estudiante y reserva.

Se conservan el recorrido de inscripción a constancia PDF y los rechazos por perfiles ajenos, folios invalidados, sesión revocada y calificación/asistencia insuficientes. Las pruebas directas de Fabián comparan datos y ocupación antes/después del rechazo de usuarios inexistentes, inactivos o con perfil incorrecto. Tres casos nuevos verifican ambos formatos históricos de habilitación y que una tabla antigua vacía no habilite a un docente activo.

## Problemas resueltos al integrar

Se resolvieron los conflictos de la pantalla académica, renderizador PDF y dependencias conservando la generación diferida y su revalidación. Se unificaron los dos esquemas de habilitación y se retiró la configuración provisional de la pantalla de grupos. Se adaptaron las cuentas sintéticas de prueba al contrato persistente de Fabián. Un curso usado en la prueba de consulta de Coordinación se publica expresamente como precondición; los registros ficticios no acreditan autorización de negocio real.

## Pendientes para revisión

La integración conjunta ya está disponible en `develop`. Las confirmaciones pendientes se indican al inicio de este documento.

## Uso de IA

Se utilizó ChatGPT (OpenAI) para comparar las ramas, resolver conflictos, unificar el esquema, adaptar las pruebas, ejecutarlas y actualizar documentación y enlaces. Los resultados corresponden a las ejecuciones conservadas.
