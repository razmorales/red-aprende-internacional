> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Actualización de requisitos de Arteaga

> Corte vigente: [integración del PR #6, 143 pruebas aprobadas](INTEGRACION_PR6_2026-11-29.md). El directorio, las habilitaciones por curso y la descarga PDF ya están conectados. Siguen por confirmar quién mantiene las habilitaciones, qué ocurre con los grupos existentes al revocar la habilitación de su docente y la revisión del diseño de constancia por Verónica.

Las fuentes funcionales son FUE-005, FUE-007 (acta 1.1) y FUE-008 tal como aparecen en el documento compartido actual. Los siguientes IDs amplían los existentes sin sustituir PER-001 a PER-005 ni RN-028-04 y RN-028-05. Se propone incorporarlos a la línea base del equipo.

| ID | Obligación observable | Fuente y estado | Criterio y prueba |
|---|---|---|---|
| RF-LA-001 | Para acceder al recorrido, el sistema valida usuario y contraseña, resuelve su perfil y ámbito desde los datos del servidor y rechaza credenciales inválidas, sesiones vencidas y cuentas inactivas. El cierre de sesión revoca el acceso. | PER-001 a PER-005. Mecanismo local propuesto por el equipo. | CA-LA-001 / CP-LA-001, tests/test_auth.py y prueba Streamlit |
| RF-LA-002 | Solo el docente asignado registra y corrige la asistencia y la calificación de estudiantes confirmados de su grupo. Una corrección anterior al cierre exige motivo y conserva valor anterior, nuevo, usuario y fecha. | FUE-005, PER-004, confirmado | CA-LA-002 / CP-LA-002, test_student_and_unassigned_teacher_cannot_record y test_preclose_correction_requires_reason_and_has_history |
| RN-LA-001 | La asistencia usa únicamente sesiones celebradas a las que el estudiante debía asistir. Las canceladas se excluyen y no generan ausencia. Una reprogramación conserva la referencia original y solo cuenta la celebrada. Sin sesiones aplicables, se muestra «Asistencia no calculable» y se bloquea la emisión. El cumplimiento se compara sin redondeo hacia arriba. | FUE-007, confirmado. Criterio interno de incorporación tardía adoptado; pendiente de validación de la clienta según DEC-LA-002. | CA-LA-003 / CP-LA-003, test_cancelled_not_absence_and_rescheduled_counted_once, test_zero_held_blocks_certificate_even_with_high_grade y test_attendance_not_rounded_up |
| RF-LA-003 | Al emitir una constancia, el sistema comprueba cierre, registros completos y ambos umbrales del curso. Solo Administración de la sede puede emitirla. El folio es único, incluye estudiante, curso, grupo y fecha y repetir la operación conserva la misma constancia activa. El rechazo presenta su causa concreta. | FUE-005, FUE-007, PER-003 y RN-028-04, confirmado | CA-LA-004 / CP-LA-004, test_two_students_and_idempotent_certificate, test_grade_below_threshold_rejected y test_concurrent_emission_returns_one_certificate |
| RF-LA-004 | El estudiante consulta únicamente sus propios resultados y constancias. Un usuario de otra sede o un docente no asignado no accede ni modifica registros fuera de su ámbito. Dirección consulta la red, Coordinación su país y Administración su sede. | PER-001 a PER-005, confirmado | CA-LA-005 / CP-LA-005, test_student_cannot_read_another_student y test_admin_other_site_cannot_modify_and_data_unchanged |
| DAT-LA-001 | Los cambios académicos y su historial se guardan en la misma transacción. Si falla la persistencia del historial, se revierte la modificación. Las sesiones importadas conservan sus IDs y referencias y los conflictos se rechazan. | Decisión técnica propuesta para cumplir la conservación del historial | CA-LA-006 / CP-LA-006, test_failed_audit_rolls_back_academic_change y test_import_old_sessions_preserves_records_and_rejects_conflict |

## Criterios existentes cubiertos

RN-028-04 / CA-RN-028-04: Coordinación cierra solo grupos de su país, con todas las sesiones celebradas o canceladas, asistencia completa y calificación final para cada estudiante confirmado. Pruebas `test_closure_requires_all_records_and_same_country` y `test_planned_sessions_block_closure`.

RN-028-05 / CA-RN-028-05: el docente solicita con motivo, Coordinación del país autoriza sin autoautorización y el docente solicitante aplica exclusivamente el nuevo valor aprobado. Se conserva el cierre y el historial de solicitante, autorizador, ejecutor y fechas. La constancia afectada se invalida y la sustituta conserva referencia a la anterior. Pruebas `test_authorized_correction_invalidates_and_links_certificate` y `test_correction_below_minimum_prevents_reissue`.

## Propuestas y pendientes

DEC-LA-001: autenticación local, ocho horas por sesión, mínimo de doce caracteres y aprovisionamiento por consola. Un perfil por cuenta. Requiere revisión técnica del equipo.

DEC-LA-002 — criterio interno adoptado el 29/11/2026: contar únicamente sesiones celebradas cuya fecha sea igual o posterior a la confirmación de la inscripción. Una reserva pendiente no habilita asistencia; las sesiones anteriores y canceladas no generan ausencia. Sin sesiones aplicables, asistencia no calculable y constancia bloqueada. Se conservan ambos umbrales y no se redondea hacia arriba. No se añade un mínimo de sesiones diferente del acordado: una incorporación muy tardía podría cumplir con pocas sesiones; esta consecuencia debe validar Verónica. Los datos antiguos sin evento de confirmación requieren conciliación antes de usarse como evidencia. El uso técnico de la fecha de solicitud no constituye política aceptada por la clienta.

PEN-LA-001 — resuelto internamente el 29/11/2026, pendiente de validación de la clienta: Administración de Sede declara celebrada o cancelada una sesión de su sede y conserva el historial. Se rechaza declarar celebrada una sesión futura. El docente asignado registra asistencia y evaluación; Coordinación del país verifica la integridad antes del cierre. Esta decisión mantiene la separación de permisos implementada.

PEN-LA-002: revisión por otro integrante, validación de las propuestas, revisión visual y demostración con Verónica. La ejecución automatizada no registra estas revisiones como realizadas.

## Incremento PDF y directorio del 29 de noviembre

| ID propuesto | Obligación y criterio | Evidencia |
|---|---|---|
| RF-LA-003, ampliación | La constancia vigente se descarga como PDF con folio, participante, curso, grupo y fecha ya guardados. No crea folios. La descarga revalida identidad, ámbito, invalidación y elegibilidad al solicitar el archivo. | tests/test_certificate_download.py y recorrido de tests/test_interfaces_integradas.py |
| RF-LA-005 / CA-LA-007 | Personal autorizado consulta identificador, nombre de usuario y país de estudiantes existentes y activos. La selección por ID rechaza inactivos, inexistentes y otro perfil. El directorio no concede permisos sobre inscripciones. | tests/test_user_directory.py y tests/test_directory_ui.py |
| DAT-LA-002 / CA-LA-008 | Registrar habilitación por par curso-docente, estado e historial de valor anterior/nuevo, usuario y fecha. Ser docente activo no implica habilitación. Se exigen ambas condiciones, y se conserva información previa sin crear habilitaciones implícitas. | tests/test_user_directory.py |
| PER-LA-001, propuesta | Dirección registra y revoca habilitaciones; personal autorizado consulta el directorio. Este permiso de mantenimiento requiere revisión del equipo y la cliente. | tests/test_user_directory.py y tests/test_directory_ui.py |

Los criterios anteriores son ampliaciones evolutivas para revisión del SRS, sin alterar los mínimos de aprobación ni el flujo autorizado de correcciones. La muestra PDF es diseño propuesto basado en Gaytán. Resultados, contrato de integración y pendientes en `ARTEAGA_PDF_DIRECTORIO_2026-11-29.md`.

## Evidencia de conexión con las ramas del equipo

RF-LA-005, DAT-LA-002 y la ampliación PDF de RF-LA-003 se probaron conectados con la pantalla de grupos del PR #3 y el backend de Fabián. La reserva valida cuenta existente, perfil estudiante y estado activo dentro de la transacción. La creación de grupo exige cuenta docente activa y relación habilitada del curso, con independencia del callback. Una sola tabla compatible conserva habilitación, revocación, fechas e historial. Corte histórico de integración: 138 pruebas aprobadas, con registro en `docs/evidencias/arteaga_pdf/integracion_pr3_fabian_2026-11-29.txt`. El permiso de mantenimiento PER-LA-001 sigue propuesto para revisión.
