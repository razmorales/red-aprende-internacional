> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Propuesta de actualización SRS — interfaces y horarios

Complemento al SRS 1.1, no sustituye el documento aprobado. IDs CP-JA son propuestas, por cotejar con Fabián. Fuentes: acta 1.1, FUE-005 y FUE-007; prototipo v0.3; asignación 26/11/2026.

## Interfaces externas
Aplicación web Streamlit, menú Inicio/Cursos/Grupos/Inscripciones/Sesiones/Académico/Constancias. La interfaz final debe recibir identidad validada en servidor y aplicar permisos por rol, país, sede, asignación y registros propios. La demo no satisface esta condición. No se implementa videoconferencia ni cobro propio. Mostrar precio original antes de solicitar reserva, estado de reserva/pago, plazo, alternativas del mismo curso y errores claros.

## Horarios y sesiones
Mostrar fecha, hora y zona de sede y equivalencia del usuario para el mismo instante. Participación entre países permitida. Propuesta técnica: persistir UTC con zona, utilizar IANA America/Mexico_City, America/Bogota y Europe/Madrid; rechazar horas locales ambiguas/inexistentes hasta acordar selección explícita. Identificador de grupo debe existir y sede debe derivarse del grupo. Administración de sede organiza sus sesiones; estudiante accede solo a las sesiones de sus inscripciones confirmadas, sujeto a verificación de permisos en servidor.

La cancelación conserva el registro e impide ofrecer el enlace en la interfaz. Reprogramar conserva el identificador anterior y crea un reemplazo único directo. Solo sesiones celebradas cuentan en asistencia; canceladas no generan ausencia. Sin sesiones celebradas: «Asistencia no calculable», constancia bloqueada. La implementación del cálculo y cierre corresponde al módulo académico pendiente. Los umbrales piloto son 80 % y 70/100, ambos, sin redondear asistencia inferior.

## Aceptación propuesta
- CP-JA-01/02: equivalencia de fecha y hora en tres zonas, incluyendo cambio de día y horario de verano.
- CP-JA-03/04/05: rechazo de enlace vacío/no HTTPS, registro y consulta persistente.
- CP-JA-06/07/08: cancelación, acceso visual bloqueado, reprogramación vinculada y no duplicada.
- CP-JA-09: excluir canceladas y contar solo celebradas; probar 4/4 y 4/5, y cero celebradas. Pendiente integración.
- CP-JA-10: estudiante único consulta curso, grupo, reserva, pago, sesión y resultado académico/constancia. Pendiente ejecución integral.
- CP-JA-11: otro estudiante no consulta inscripciones ajenas; administración fuera de sede no modifica sesiones. Pendiente autenticación real y pruebas negativas completas.

## Cambios y validación
No se atribuyen nuevas reglas a Verónica. Se requiere revisión del cliente coordinada por Raziel y actualización formal del SRS con fecha, evidencia y resolución de observaciones. El enlace externo de prueba no es una videoconferencia real. La base de sesiones independiente y las identidades demo deben sustituirse por contratos acordados antes del despliegue.

## Estado de validación posterior
CP-JA-10: recorrido parcial observado en laboratorio hasta consulta de sesión vinculada, con inscripción confirmada. Resultado académico y constancia siguen pendientes. CP-JA-09 y CP-JA-11: no se declara validación integral. Prototipo conceptual de 13 pantallas conectado en Figma, pendiente de comprobar navegación completa. No se han incorporado comentarios nuevos de la clienta.
