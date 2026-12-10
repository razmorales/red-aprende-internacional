# Cobertura y estado de aceptación

Corte documental del 9 de diciembre de 2026. Código presentado: `d36d62dd1da736784e5101549563a8baaaf1729c`, etiqueta `entrega-final-2026-12-09`. **Versión aceptada y CP-007 cerrado por FUE-012 a las 13:03:52.** Esta tabla resume los criterios del alcance; las fichas conservan entradas, procedimiento, esperado y obtenido. La aceptación de la evidencia aislada no la convierte en ejecución manual de la página pública.

## Criterios comprobados

| Requisito o criterio vigente | Comprobación y resultado | Estado y evidencia |
|---|---|---|
| RF-001; RF-002; CA-DIC-01 | Curso publicado, precio definido y grupo con docente habilitado. La apertura sin precio o con docente no habilitado se rechaza. | Cumplido en suite y AppTest: `test_courses`, `test_groups`, `test_directory_ui`; salida CI. Configuración es precondición de T1–T4. |
| RF-003; RF-004; RN-028-01 | Reserva de 30 minutos; pago antes del límite confirma; en el límite o después no confirma una reserva vencida. | Cumplido en laboratorio: RV-01 a RV-04; reloj controlado. No se esperaron 30 minutos reales en la web. |
| RF-003; RF-004; RN-028-02 y RN-028-03 | Duplicado y dos solicitudes al último lugar no generan sobrecupo; recuentos consistentes. | Cumplido en laboratorio: RV y dos cargas aisladas; entradas y salidas en los JSON. No es concurrencia manual en Neon. |
| RF-003; regla de moneda del acta 1.1 | Pago conserva importe, moneda e identificador; consulta según perfil. | Cumplido en RV y recorrido WEB histórico. El 9/12 se verificaron versión y resultados conservados; no se repitió toda la inscripción publicada. |
| RF-LA-001; PER-001 a PER-005 | Login y alcance por rol, país, sede y titular; operaciones ajenas rechazadas sin cambios. | Cumplido en suite de identidad, permisos e interfaz y escenarios RV. Cuentas del piloto ficticias. |
| T2; RN-028-04 | Horarios por zona; sesión futura no se celebra; cancelada no produce ausencia ni denominador. | Cumplido en suite y recorrido WEB del 5/12, conservado como antecedente. La evidencia nueva de dominio corresponde al código del corte. |
| T3; RN-028-04 | Cierre autorizado con sesiones resueltas y registros completos; inscripción tardía y cero sesiones aplicables. | Cumplido en suite académica y de sesiones: cierre incompleto rechazado; sesión cancelada excluida. |
| RN-028-05 | Corrección con autorización independiente e historial; invalidación y referencia de constancia anterior. | Cumplido en suite académica: corrección autorizada, rechazo por debajo del umbral y descarga vigente. No se alteró el grupo público cerrado para demostrarlo. |
| DAT-007; CP-007 | Estudiante inexistente, inactivo o de otro perfil: cero nuevas reservas, pagos y eventos. | Cumplido: CP-007, CP-007-I y CP-007-P en comprobacion.json. CERRADO por Verónica en FUE-012. |
| RN-DIC-01; CA-DIC-01 | Dirección mantiene habilitaciones por curso; Coordinación consulta; se valida al confirmar. | Cumplido: suite de directorio y grupos; AppTest autenticado. |
| RN-DIC-02; CA-DIC-02 | Revocación bloquea nuevas capturas sin borrar registros anteriores. | Cumplido: DOC-01 y `test_revocation_blocks_captures_and_preserves_records`. |
| RN-DIC-03; CA-DIC-03 y CA-DIC-04 | Sustituto habilitado con motivo; país propio y grupo abierto; conserva autoría y continúa. | Cumplido: DOC-02, suite académica y AppTest del formulario de relevo; ámbito ajeno y grupo cerrado rechazados. |
| RF-LA-003; RN-DIC-05; CA-DIC-05 | A cumple asistencia y nota: PDF con folio; B del mismo grupo no cumple: rechazo con motivo. | Cumplido en REC-A/REC-B y consulta publicada del 9/12. PDF real incluido. Laboratorio A: 80/100; público A: 70/100; son grupos distintos. |
| RN-DIC-04; CA-DIC-06 | Conservar datos tras reinicio y poder recuperar respaldo. | Reinicio público verificado el 5/12; resultados originales consultados el 9/12. Restauración de 18 tablas conforme en laboratorio del corte. No se repitió el reinicio completo el 9/12. |
| RN-DIC-06 | Código identificado, evidencias separadas por entorno y sin credenciales públicas. | Cumplido documentalmente: versión observada en web; CI y commit publicado tienen árbol de archivos idéntico. Entrega de cuentas por canal privado aún por confirmar. |

Evidencia del corte: [resumen de CI](../evidencias/cierre_2026-12-09/ci/summary.json), [suite](../evidencias/cierre_2026-12-09/ci/suite.txt), [ocho escenarios RV](../evidencias/cierre_2026-12-09/ci/revision_veronica.json), [siete comprobaciones de cierre](../evidencias/cierre_2026-12-09/ci/cierre_final/comprobacion.json) y [consultas públicas](../evidencias/cierre_2026-12-09/README.md). El detalle histórico WEB está fechado y no se presenta como una repetición completa sobre el corte nuevo.

## Fallidos, no probados y conformidad

| Estado | Qué significa en esta entrega | Consecuencia |
|---|---|---|
| Fallidos en la ejecución final | Cero fallos y cero errores en las 148 pruebas PostgreSQL ejecutadas. SQLite: 147 aprobadas y cinco específicas de PostgreSQL omitidas. | No se declara que todo el SRS o todo entorno posible esté probado por el total de la suite. Cuatro pruebas específicas de SQLite no integran la suite PostgreSQL. |
| Sin probar manualmente en la web del corte | Concurrencia al último lugar; revocación y relevo; correcciones e invalidación; recuperación tras nueva suspensión. | Existen pruebas aisladas y antecedentes fechados, para esas excepciones. Las cuatro tareas principales sí se repitieron el 10/12 sobre el alojamiento final, con capturas actuales. |
| Sin medición válida | P95 HTTP y disponibilidad continua del alojamiento gratuito; satisfacción numérica de la clienta. | No se promete respuesta web de 1000 ms, disponibilidad continua ni una calificación de satisfacción inventada. |
| Figma: cobertura manual limitada | Informe de Gaytán: cuatro recorridos y acceso anónimo revisados; 102 conexiones examinadas estructuralmente. | No equivale a haber pulsado individualmente las 102 conexiones ni a una comprobación independiente del profesor. |
| Conformidad obtenida | Verónica aceptó la versión etiquetada y cerró CP-007; aceptó también la evidencia aislada de revocación y relevo. | No queda pendiente otra confirmación sobre este piloto; se mantienen pagos simulados y límites de alojamiento. Fuente: FUE-012 y minuta del 9/12. |

El estado técnico conforme se refiere al entorno y evidencia citados. La aceptación de negocio quedó confirmada por Verónica, no deducida de un resultado automatizado. [Aceptación original](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796843032090519).


## Confirmación posterior para presentar · FUE-013

El 9/12 a las 23:23:04 Verónica confirmó que la aplicación abre la pantalla de acceso y que la etiqueta corresponde a `d36d62d`; autorizó presentar esa versión el 10/12 y mantuvo CP-007 cerrado. **No confirmó recibir el archivo privado ni iniciar sesión con las cuentas**: las diez quedan verificadas por el equipo. Pidió comprobar antes de presentar que el servicio esté activo y tener disponibles las cuentas de los perfiles. [Confirmación y pendientes](Confirmacion_presentacion_2026-12-10.md). Esta actualización no cambia el código aceptado ni acredita un ensayo o nuevas pruebas manuales.


## Ampliación manual del 10/12 · mismo código entregado

T1–T4 se ejecutaron de inicio a resultado con un grupo nuevo: A y B, dos pagos simulados de 350 MXN, horarios 16:10/17:10/23:10, sesión celebrada y cancelada, resultados 100 %/0 % y nota 70 para ambos, cierre por Coordinación, rechazo de B y constancia PDF de A. [Entradas, procedimiento, esperado, obtenido y archivos](../evidencias/recorrido_publicado_2026-12-10/README.md). Las filas anteriores conservan las fuentes y fechas de sus comprobaciones originales; esta ampliación acredita la repetición principal del código d36d62d.
