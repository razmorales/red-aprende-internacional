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

## Verificación pendiente del código definitivo

Repetir el guion original sin instrumentación en dos bases temporales, conservar JSON, ejecutar suite completa y ocho escenarios RV. Registrar resultados reales antes del PR. El experimento previo cumple la meta, pero no sustituye la medición del código incorporado. Si falla, investigar distribución de esperas y equidad antes de ajustar parámetros o plantear otro motor. No confundir con medición HTTP/UI.
