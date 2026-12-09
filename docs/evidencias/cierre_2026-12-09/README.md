# Evidencias de cierre · 9 de diciembre de 2026

Decisiones de origen: [FUE-011, Verónica el 8 de diciembre](../../validacion/Minuta_2026-12-08.md). **Piloto aceptado y CP-007 cerrado en FUE-012, 9/12 a las 13:03:52.** La clienta aceptó también la evidencia aislada de revocación y relevo. [Minuta de aceptación](../../validacion/Minuta_2026-12-09.md) · [Respuesta íntegra](../../validacion/Respuesta_Veronica_2026-12-09.txt).

## Código y correspondencia

- Versión publicada y mostrada por la aplicación: `d36d62dd1da736784e5101549563a8baaaf1729c`.
- Etiqueta: `entrega-final-2026-12-09`.
- [PR #11](https://github.com/razmorales/red-aprende-internacional/pull/11).
- [Actions aprobado](https://github.com/razmorales/red-aprende-internacional/actions/runs/48340639859).
- El merge temporal de CI `29108ebb3b5b46e6081a69fb842e4401cd405c60` y el commit publicado tienen el mismo árbol: `1c62e05bd0ccd70979fc3b09ffd11a6d9940e7ce`. Se compararon el objeto de GitHub y el objeto local. Son identificadores de commit distintos, con archivos idénticos.

## Resultados y archivos

| Entorno | Resultado | Evidencia |
|---|---|---|
| SQLite local | 147 aprobadas y cinco omitidas exclusivas de PostgreSQL | [Salida](pruebas_sqlite.txt) |
| PostgreSQL 16.16 aislado | 148/148 aprobadas, sin omisiones | [Resumen](ci/summary.json) · [Suite](ci/suite.txt) |
| Reserva y pagos | Ocho escenarios conformes | [Entradas y salidas](ci/revision_veronica.json) |
| Cierre específico | Siete casos conformes: CP-007 y variantes, revocación, relevo y recorrido A/B | [Comprobación](ci/cierre_final/comprobacion.json) · [Constancia generada](ci/cierre_final/Constancia_A.pdf) |
| Carga aislada | Dos ejecuciones de doscientas operaciones cada una, sin errores ni sobrecupo | [Carga 1](ci/carga_1.json) · [Carga 2](ci/carga_2.json) |
| Respaldo aislado | Dieciocho tablas con filas iguales, elegibilidad y escritura posterior conformes | [Resultado](ci/backup_restore.json) |
| Página publicada | Versión exacta, mismo folio para A y motivo de no emisión de B | [Versión](publicado/version.txt) · [Consulta A](publicado/constancia.txt) · [Consulta B](publicado/rechazo_B.txt) |
| Descarga pública actual | Mismo folio `2103c5c7-e41b-498b-a7d7-d150bb78a6d7`, diseño aceptado | [PDF](publicado/Constancia_A.pdf) |

No se suman las suites de SQLite y PostgreSQL ni se cuentan las comprobaciones de distintos entornos como nuevos casos unitarios. Los siete casos se reproducen con `python -m examples.comprobacion_cierre`, exclusivamente sobre bases temporales. El laboratorio PostgreSQL también los ejecuta en esquemas descartables.

CP-007 rechazó las tres identidades sintéticas y conservó los recuentos de reservas, pagos y eventos. El relevo conservó los eventos del docente anterior y permitió continuar al sustituto. El formulario de sustitución se comprobó mediante AppTest autenticado; no se revocaron docentes ni se alteraron registros del piloto público para esa prueba.

El recorrido aislado de cierre usa un grupo descartable y produce A: 100 %, 80/100 después del relevo; B: 0 %, 70/100. Es distinto del recorrido público original, que conserva A: 100 %, 70/100 y B: 0 %, 70/100. Cada evidencia mantiene sus identificadores y su entorno.

Los artefactos seleccionados se revisaron antes de publicarlos. Contienen datos y cuentas ficticios; no incluyen contraseñas, cadenas privadas de conexión, firmas manuscritas ni archivos de respaldo. Los tiempos de carga corresponden a funciones y base de datos, sin HTTP ni interfaz, y no garantizan el rendimiento extremo a extremo del servicio gratuito.
