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
Estado: código preparado con apoyo de ChatGPT; ejecución, resultados, revisión independiente y coordinación del contrato pendientes. No se afirma aceptación de cliente ni resultados aún no obtenidos. Conservar evidencia histórica del 27 y 29 de noviembre.
