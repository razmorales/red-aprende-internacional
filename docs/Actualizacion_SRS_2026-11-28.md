> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Aclaraciones confirmadas para el SRS

Fuente FUE-008: https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1795822287526159

## RN-028-01 — Vencimiento exacto

La reserva vence cuando el reloj del servidor alcanza solicitud + 30 minutos. Un pago aprobado exactamente al vencer o después queda sin confirmar y libera el lugar. Antes del límite puede confirmar la reserva vigente.

## RN-028-02 — Inscripción única

Un estudiante puede tener una sola reserva vigente o inscripción confirmada para el mismo grupo. Tras vencer una reserva puede iniciar otra solicitud si hay cupo.

## RN-028-03 — Disponibilidad

Lugares disponibles = capacidad − reservas vigentes − inscripciones confirmadas. Al aprobarse el pago de una reserva vigente se conserva un único lugar ocupado.

## RN-028-04 — Cierre académico

Coordinación de País cierra únicamente grupos de su país. Todas sus sesiones deben estar celebradas o canceladas y cada estudiante con inscripción confirmada debe tener asistencia completa en las sesiones celebradas y calificación final. Si falta información, el sistema identifica qué registro impide cerrar.

## RN-028-05 — Corrección posterior al cierre

El docente solicita y justifica la corrección. Coordinación de País autoriza y el docente aplica exclusivamente el cambio autorizado. El grupo sigue cerrado. El historial conserva valores anterior y nuevo, motivo, solicitante, autorizador, ejecutor y fechas. Una persona no puede autorizar su propia solicitud.

La versión 1.2 del SRS incorpora estos acuerdos. El acta 1.1 conserva su versión aceptada. Cierre académico y correcciones aún requieren implementación y pruebas.
