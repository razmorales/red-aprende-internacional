> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Revisión e integración del PR #6

29 de noviembre de 2026. Revisión coordinada por Raziel Morales Pérez. Base integrada e253605; rama de Fabián revisada en 6d86122 (código de optimización acf9191).

## Cambio comprobado

La reserva adquiere BEGIN IMMEDIATE mediante esperas cortas y acotadas. Solo reintenta SQLITE_BUSY antes de que exista una transacción; no repite escrituras, cambios de estado ni COMMIT. Respeta el presupuesto de busy_timeout y restaura el valor original tanto al conseguir el bloqueo como al fallar. Los errores distintos de SQLITE_BUSY no se reintentan.

La revisión del código y las pruebas confirman que no se modifican journal_mode, synchronous, validaciones de usuarios, habilitaciones, precio, cupos, historial o límites de vencimiento. No se activó WAL ni se redujo la concurrencia para cumplir la meta.

## Repetición independiente

- 143 pruebas ejecutadas: 143 aprobadas, cero fallidas y cero omitidas, en 28.797 s. Incluye cuatro casos nuevos de adquisición, reintento, agotamiento y error no reintentable del bloqueo.
- Ocho escenarios de Verónica repetidos y conformes. No se suman al conteo de la suite.
- Dos cargas finales consecutivas, ejecutadas después de terminar la suite, con base temporal nueva en cada repetición.

Condiciones: 20 hilos, cinco rondas, 100 cursos, 300 grupos, 3,000 inscripciones iniciales y 100 muestras por operación. Entorno: Linux, Python 3.12.3, SQLite 3.45.1. Son funciones locales Python/SQLite, sin HTTP ni tiempo de renderizado.

| Repetición | P95 consulta | P95 reserva | Operaciones exitosas | Integridad |
|---|---|---|---|---|
| 1 | 184.508 ms | 145.212 ms | 200 / 200 | Cero sobrecupos; consistente |
| 2 | 164.189 ms | 146.774 ms | 200 / 200 | Cero sobrecupos; consistente |

Meta: P95 ≤ 1,000 ms para cada operación. Ambas repeticiones cumplen la meta local, con 400 operaciones exitosas y ninguna fallida. No se combinan las muestras para presentar un P95 artificial.

Se conserva además una ejecución exploratoria de 200 operaciones concurrente con la suite, identificada expresamente en su JSON; no se utiliza como una de las dos repeticiones finales. Sus valores fueron consulta 174.456 ms y reserva 138.896 ms.

## Evidencia y reproducción

```sh
python -m unittest discover -s tests -v
python -m examples.load_fabian --output /tmp/carga_r1.json
python -m examples.load_fabian --output /tmp/carga_r2.json
python -m examples.revision_veronica --output /tmp/casos_veronica.json
```

Ejecutar las dos cargas consecutivamente después de finalizar la suite si se quieren reproducir estas condiciones.

- [Pruebas](evidencias/integracion_pr6/pruebas_2026-11-29.txt).
- [Carga final 1](evidencias/integracion_pr6/carga_r1_2026-11-29.json).
- [Carga final 2](evidencias/integracion_pr6/carga_r2_2026-11-29.json).
- [Escenarios de Verónica](evidencias/integracion_pr6/casos_veronica_2026-11-29.json).
- [Antecedente exploratorio](evidencias/integracion_pr6/carga_exploratoria_2026-11-29.json).
- [Diagnóstico y ejecuciones de Fabián](Optimizacion_reserva_Fabian_2026-11-29.md).

El diagnóstico instrumentado de Fabián atribuyó la mayor espera a la adquisición del bloqueo. Su base instrumentada y las cargas antiguas se conservan como antecedentes. Los percentiles de fases no son aditivos.

## Estado de pendientes

La desviación de rendimiento de reserva del corte anterior queda resuelta en estas condiciones locales, con repetición independiente. Sigue pendiente medir el recorrido web completo con login y pantallas; no se afirma cumplimiento bajo cualquier entorno o carga, ni equidad de la espera entre solicitantes.

La aceptación del incremento y del diseño PDF por Verónica, las decisiones de negocio aún propuestas y la comprobación de las pantallas nuevas en el Figma compartido conservan su estado. Los informes de 96 y 139 pruebas documentan versiones anteriores, no son el corte actual.

## Uso de IA

Se utilizó ChatGPT (OpenAI) como apoyo en revisión, ejecución independiente y organización de evidencias. Los resultados descritos proceden de las ejecuciones guardadas, no de una predicción ni de una aceptación atribuida a la clienta.
