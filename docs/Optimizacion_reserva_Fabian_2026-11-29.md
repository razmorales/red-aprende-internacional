> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Diagnóstico y optimización de reserva · 29/11/2026

Base develop: e2536051c5711cf3cbfce6a83dd0e1c3f167cad5. Responsable: Fabián. Apoyo de ChatGPT en diagnóstico y código. No se modifica el SRS compartido.

## Diagnóstico experimental (Ubuntu, Python 3.12.3)

Mismo guion de carga: 20 hilos, cinco rondas, 100 cursos, 300 grupos, 3,000 inscripciones iniciales; 100 consultas y 100 reservas por ejecución; meta P95 <= 1,000 ms. Bases temporales independientes. Se instrumentó BEGIN IMMEDIATE, salida del contexto transaccional y tiempo restante. Los percentiles de componentes no son aditivos.

| Medición P95 (ms) | Base instrumentada | Reintentos cortos experimentales |
|---|---:|---:|
| Consulta | 103.227 | 102.937 |
| Reserva | 1234.764 | 149.677 |
| Adquisición de bloqueo | 1230.343 | 145.077 |
| Salida de transacción | 7.795 | 6.172 |
| Resto | 0.954 | 0.760 |

200/200 operaciones exitosas en cada ejecución, cero sobrecupos y consistencia verificada. Los tiempos indican que domina la adquisición del bloqueo, no prueban que la misma mejora se obtenga en cualquier equipo o carga.

## Cambio propuesto

Solo reserve adquiere BEGIN IMMEDIATE mediante esperas de hasta 20 ms y reintentos separados por hasta 2 ms. Se conserva el presupuesto original busy_timeout de la conexión (10 s por defecto), se restaura incluso ante excepciones, y solo se reintenta SQLITE_BUSY antes de iniciar la transacción. No se reintentan INSERT, UPDATE, COMMIT ni otros errores. Se conservan validaciones, reloj posterior a adquirir bloqueo, atomicidad, expiración, duplicados, historial, cupos y configuración de durabilidad. No se cambia WAL ni se reduce carga. El plazo de espera es acotado de forma aproximada por reloj monotónico; el planificador puede añadir latencia. No garantiza equidad ni tiempo máximo de respuesta.

## Verificación del código definitivo

Commit probado: acf9191a484fa940b9ff8dd9fd00ccd60fe9bbe5, ejecutado por Fabián en Ubuntu. Se mantuvo el guion original, sin instrumentación adicional, con las mismas condiciones y meta.

| Indicador (ms) | Primera ejecución | Segunda ejecución |
|---|---:|---:|
| P95 consulta | 99.788 | 99.005 |
| P95 reserva | 136.350 | 136.596 |
| Media reserva | 70.602 | 73.298 |
| Máximo reserva | 148.422 | 148.835 |

Cada ejecución: 100/100 consultas y 100/100 reservas exitosas, cero fallos, cero sobrecupos y consistencia verificada. Ambas cumplen la meta local P95 <= 1,000 ms. Frente al diagnóstico base instrumentado (1,234.764 ms), el P95 de la primera ejecución definitiva disminuyó 88.96%; la comparación tiene la limitación de que el diagnóstico sí incluía instrumentación.

Suite: 143/143 aprobadas en 30.179 s, incluidas las cuatro pruebas nuevas de adquisición, reintento, agotamiento del tiempo de espera y propagación de otros errores. Ocho escenarios RV aprobados por separado. El recorrido E2E mantiene grupo, pagos, elegibilidad y descarga de constancia.

### Evidencias incorporadas en GitHub (d07f2fe)

- docs/evidencias/diagnostico_reserva_base_2026-11-29.json
- docs/evidencias/diagnostico_reserva_optimizado_2026-11-29.json
- docs/evidencias/carga_optimizada_2026-11-29.json
- docs/evidencias/carga_optimizada_2026-11-29_r2.json
- docs/evidencias/pruebas_optimizacion_2026-11-29.txt
- docs/evidencias/revision_optimizada_2026-11-29.json

Conclusión: la meta local se cumple en las dos repeticiones definitivas. Se conservan las mediciones históricas fallidas y el experimento WAL como antecedentes. No se declara cumplimiento extremo a extremo HTTP/UI ni garantía de equidad o latencia bajo otras cargas. Pendiente revisión del equipo y fusión del nuevo PR. La actualización del SRS consolidado queda a cargo del líder; no se modifica desde esta rama.
