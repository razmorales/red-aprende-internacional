> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Integración de cursos, grupos, inscripciones y pagos

## Cambios

Raziel integró la rama de Fabián `feature/grupos-fabian` en `feature/cursos-raziel`, conservando los commits originales. La operación de apertura de grupos ya llama al bloqueo de umbrales del curso dentro de la misma transacción. El catálogo, la reserva y el pago usan los mismos identificadores y la misma base SQLite.

Se incorporó como fuente la respuesta de Verónica del 27 de noviembre:
https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1795822287526159

La regla de vencimiento exacto y el bloqueo de duplicados pasan de propuestas a decisiones confirmadas. También se confirmó el conteo de reservas e inscripciones. Las reglas de cierre y corrección posterior corresponden al módulo académico pendiente de integrar.

## Verificación ejecutada

- 40 pruebas automatizadas aprobadas. Incluyen persistencia, autorizaciones, rollback, consistencia del último cupo y pagos antes y exactamente en el vencimiento.
- Se añadió el caso de aprobación un microsegundo antes del vencimiento. Confirma la inscripción y conserva un único lugar ocupado.
- El demostrador integrado ejecutó seis escenarios aprobados: último cupo concurrente, moneda consultada por dos perfiles, cancelación pagada, pago rechazado, reserva vencida y pago aprobado después del vencimiento.

Resultados completos en `evidencias/pruebas_integracion_2026-11-28.txt` y `evidencias/integracion_2026-11-28.json`.

## Ejecutar

```bash
python3 -m unittest discover -s tests -v
python3 -m examples.demo_fabian --output /tmp/evidencia_integracion.json
```

Se usa una base temporal, identidades y docentes ficticios, y un reloj controlado para comprobar los límites. La habilitación del docente se simula mediante un callback de prueba. Los tiempos medidos corresponden a funciones locales, no al tiempo de respuesta de una aplicación web completa.

## Estado para revisión

Se puede ejecutar el recorrido local de curso publicado, grupo, precio, apertura de inscripciones, reserva y pago simulado. La autenticación real, las pantallas, las sesiones, la asistencia, la evaluación y las constancias siguen pendientes de integración. Los seis escenarios completos solicitados por la clienta aún no están demostrados en una aplicación con interfaz.

La actualización del SRS en Drive sigue pendiente. Debe conservar la fuente del 27 de noviembre y reflejar las cinco decisiones confirmadas sin modificar retroactivamente el acta 1.1 aceptada.

## Uso de IA

ChatGPT de OpenAI apoyó la revisión de compatibilidad, la actualización de estados de las decisiones, el nuevo caso límite y este registro. Los comandos y las pruebas se ejecutaron en el entorno local de Raziel. La demostración humana y la revisión de la clienta quedan pendientes.
