> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Correcciones de integridad · Fabián · 29/11/2026

Base: develop 5d8dd8f8d0994bcea13020b5df6560123e2931ee. RF-002, RF-003, DAT-007, CP-002, CP-003 y CP-007.
No se sustituye la interfaz de Gaytán ni se modifica la lógica de precio y apertura.

## Contrato técnico propuesto para Arteaga y Gaytán

- `app.teacher_courses` utiliza la tabla `teacher_courses(course_id, teacher_id, enabled_at)`, con clave compuesta y referencias a cursos y users.
- `teacher_courses.enable(db, course_id, teacher_id)` es aprovisionamiento explícito de servidor/CLI, no una función pública ni una decisión sobre qué rol de negocio puede otorgar habilitaciones. Confirmar con Arteaga el esquema y con el equipo la responsabilidad de aprovisionamiento.
- `teacher_courses.is_enabled(db, course_id, teacher_id)` verifica relación, rol y cuenta activa.
- `teacher_courses.list_enabled(db, course_id)` devuelve dicts con id y username; no requiere RAI_TEACHER_COURSES. La pantalla debe mantener la autenticación y restricciones de rol.
- Gaytán: sustituir el cuerpo de `group_ui.habilitados` por `return teacher_courses.list_enabled(db, course_id)` e importar el módulo. El callback de `groups.create` puede llamar `teacher_courses.is_enabled(db,cid,tid)`. El backend comprueba la relación persistida aunque el callback devuelva True. Su PR #3 no se modifica aquí.
- El aprovisionamiento de demostración registra explícitamente el docente ficticio para su curso; no se deducen habilitaciones de cuentas activas ni de grupos antiguos. En bases previas, ejecutar el aprovisionamiento explícito para los pares autorizados, sin sobrescribir registros. Ejemplo: `python -m examples.enable_teacher --db RUTA --course-id ID_CURSO --teacher-id ID_DOCENTE`.
- `enrollments.reserve` verifica existencia, rol y estado activo dentro de BEGIN IMMEDIATE antes de modificar reservas, pagos, historial o cupos. La identidad del llamante sigue siendo de servidor; este control no sustituye la autenticación.

## Pruebas y evidencias

Se agregan 12 pruebas de regresión directas en tests/test_integridad_fabian.py: cuenta activa, inexistente, inactiva o rol falso; docente habilitado, distinto curso, inactivo, inexistente o rol incorrecto; callback; listado; y referencias inválidas. Los rechazos comparan el volcado de la base y ocupación antes/después.
Se adaptan exclusivamente los datos de prueba y aprovisionamiento necesarios para que los escenarios anteriores utilicen cuentas y habilitaciones persistidas. Las cuentas sintéticas de pruebas de dominio no son utilizables para iniciar sesión.
Ejecutar:
```
python -m unittest discover -s tests -v
python -m examples.load_fabian --output docs/evidencias/evidencia_carga_fabian_2026-11-29.json
python -m examples.revision_veronica --output docs/evidencias/revision_veronica_fabian_2026-11-29.json
```
## Resultados del corte de Fabián

Código verificado: 268d5b2; evidencias incorporadas en 8574cba. Entorno Ubuntu, Python 3.12.3, SQLite local y entorno virtual con dependencias del repositorio. Suite final: 108/108 aprobadas en 21.304 s; ocho escenarios RV-01 a RV-08 aprobados por separado. El recorrido E2E conserva grupo y operación de pago y comprueba emisión, rechazo y descarga de constancia. Evidencias en docs/evidencias/pruebas_fabian_2026-11-29.txt y evidencia_revision_fabian_2026-11-29.json.

### Q1 · Rendimiento

Tres ejecuciones independientes de 100 consultas y 100 reservas por ejecución, 20 hilos, 100 cursos, 300 grupos y 3,000 inscripciones iniciales. Meta interna P95 <= 1,000 ms por operación.

| Ejecución | P95 consulta (ms) | P95 reserva (ms) | Éxitos | Sobrecupos |
|---|---:|---:|---:|---:|
| Inicial | 130.814 | 1238.334 | 200/200 | 0 |
| Repetición | 99.660 | 1236.763 | 200/200 | 0 |
| Experimental WAL | 91.612 | 1034.618 | 200/200 | 0 |

La consulta cumple en las tres ejecuciones; la reserva no cumple en ninguna. Integridad consistente y cero operaciones fallidas en las tres. Se conserva WAL como experimento en base temporal, sin cambiar la configuración general. No se atribuye causalidad al cambio de sistema operativo o a una validación concreta. Medición de funciones locales, no HTTP ni interfaz. Evidencia: los tres JSON de carga del commit 8574cba.

### Q3 · Defectos

Defecto del guion examples/demo_fabian.py: la medición generaba 20 identificadores de estudiante sin aprovisionarlos. La validación nueva rechazó correctamente la operación con PermissionError. Corrección en 268d5b2: aprovisionar las cuentas sintéticas antes de medir. Verificación: ocho escenarios RV aprobados y suite repetida. Clasificación propuesta: menor, defecto del instrumento de evidencia, no del flujo de usuario. El incumplimiento de rendimiento sigue abierto como hallazgo de calidad; no se declara cero defectos globales.

### Integración y límites

El PR #4 de Arteaga reporta 138 pruebas y conecta el PR #3 de Gaytán con el commit 627df58 de Fabián. Es un corte diferente: aún no incluye 268d5b2 ni 8574cba, por lo que debe incorporar la corrección del guion y evidencias, conciliar la documentación con el esquema de habilitaciones compartido, y repetir la verificación integrada antes de cerrar. No sumar los conteos de suites. Pendiente revisión del líder, políticas de habilitación/revocación y aceptación de Verónica. Se utilizó ChatGPT como apoyo de implementación, documentación y revisión; la ejecución de las evidencias de Fabián fue realizada por el integrante en Ubuntu.
