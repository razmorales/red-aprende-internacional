# Estado actual · 9 de diciembre de 2026

## Versión y alcance

Código publicado: `d36d62dd1da736784e5101549563a8baaaf1729c`, etiqueta `entrega-final-2026-12-09`. El identificador se observó en Información del piloto el 9 de diciembre. [Código fijado](https://github.com/razmorales/red-aprende-internacional/tree/entrega-final-2026-12-09) · [Evidencia del cierre](../evidencias/cierre_2026-12-09/README.md).

Se mantienen cuatro tareas: inscripción y pago simulado; sesiones y horarios; registro y cierre académico; emisión, rechazo y consulta de constancias. Python/Streamlit y PostgreSQL para publicación; SQLite para desarrollo. El prototipo de Figma se conserva como referencia de los cuatro recorridos, sin alterar el alcance.

## Respuesta y aceptación de la clienta

La respuesta del [8 de diciembre, 22:12:57](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796789577796819) aceptó el diseño de constancia y el alojamiento gratuito y confirmó la autoridad, revocación y relevo docente. Se incorporó en [la minuta](Minuta_2026-12-08.md) y el [SRS 1.4](SRS_1_4_Cierre.md).

**PILOTO ACEPTADO · CP-007 CERRADO.** Verónica confirmó ambos puntos el [9 de diciembre a las 13:03:52](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796843032090519), tras revisar el expediente y la correspondencia entre etiqueta e informe. Aceptó expresamente la evidencia aislada de revocación y relevo, los pagos simulados y los límites de alojamiento. [Minuta de aceptación](Minuta_2026-12-09.md) · [Respuesta íntegra, FUE-012](Respuesta_Veronica_2026-12-09.txt). La aceptación procede de la clienta, no de una aprobación interna del equipo.

## Resultado comprobado

| Evidencia | Resultado y límite |
|---|---|
| SQLite | 147/147 ejecutadas conformes; cinco específicas de PostgreSQL omitidas. |
| PostgreSQL 16.16 | 148/148, sin fallos, errores u omisiones. |
| Escenarios | Ocho de reserva/pago y siete específicos de CP-007, revocación, relevo y recorrido final conformes. |
| Carga | Dos ejecuciones de doscientas operaciones; sin errores ni sobrecupos. |
| Respaldo | Dieciocho tablas con filas iguales después de restaurar; elegibilidad y escritura posterior verificadas en bases aisladas. |
| Interfaz del relevo | AppTest autenticado: Coordinación asigna al sustituto; el backend conserva registros e historial. |
| Página pública | Versión exacta observada; A mantiene 100 %, 70/100 y el folio del 5/12; B mantiene 0 %, 70/100 y el motivo de no emisión. Descarga actual del PDF aceptado. |

[Actions 48340639859](https://github.com/razmorales/red-aprende-internacional/actions/runs/48340639859) probó el merge temporal `29108ebb3b5b46e6081a69fb842e4401cd405c60`. Su árbol `1c62e05bd0ccd70979fc3b09ffd11a6d9940e7ce` es idéntico al del commit publicado; se comprobaron ambos objetos. Los resultados completos se conservan en el repositorio para no depender del artefacto temporal.

No se suman suites de distintos motores. El laboratorio de cierre usa otro grupo ficticio, con A: 100 %, 80/100 tras relevo y B: 0 %, 70/100. El recorrido público mantiene los datos originales y su propio folio. No se revocó al docente ni se alteraron calificaciones del grupo público para demostrar el relevo.

## Cinco métricas

- Q1: P95 de consulta 8.757 / 8.195 ms y reserva 96.534 / 96.391 ms en las dos cargas PostgreSQL aisladas; meta de laboratorio 1000 ms. No es P95 HTTP ni garantía del servicio gratuito.
- Q2: ejercicio controlado de restauración de validación, 0.020467 s, documentado el 30/11. No es duración de desarrollo ni respuesta a un incidente real. La comprobación actual de CP-007 rechaza las tres identidades inválidas sin efectos.
- Q3: se corrigió la brecha de nuevas capturas después de revocar y se verificó el relevo con historial. CP-007 quedó cerrado por la clienta en FUE-012; se conservan los límites y acciones de entrega, sin declarar cero pendientes globales.
- Q4: 148/148 en PostgreSQL y 147/147 ejecutadas en SQLite, con sus cinco omisiones explícitas.
- Q5: aceptación final cualitativa y expresa del piloto d36d62d, además del avance, diseño y alojamiento. No existe una valoración numérica de satisfacción; no se inventa un porcentaje o puntuación.

## Entrega y acciones pendientes

El expediente final incluye las diapositivas, la respuesta íntegra, pruebas vinculadas, versión, SRS actualizado, manuales, cambios y antecedentes fechados. La copia privada lleva firma del líder; la copia pública la omite.

La [tabla de cobertura y estado](Cobertura_aceptacion_final.md) distingue criterios comprobados, fallidos y sin probar, con entorno y evidencia. El [registro de pendientes e impacto](Pendientes_e_impacto_final.md) identifica proceso afectado, consecuencia para la clienta y acción. Ambos están integrados en el PDF final; no ocultan las verificaciones manuales que faltan sobre la versión publicada.

Raziel envió el expediente por Slack el 9/12 a las 12:51:33; Verónica lo aceptó a las 13:03:52. No se necesita otra confirmación sobre esta versión. Las diez cuentas se comprobaron y Raziel las envió por mensaje directo a las 15:03; falta el acuse de recepción. También quedan por confirmar el ensayo cronometrado y la entrega académica. Las credenciales no forman parte del repositorio ni del expediente público.

## Antecedentes

El [recorrido público del 5/12](../evidencias/despliegue_2026-12-05/README.md), las 143/144 pruebas de cortes anteriores y los informes de integrantes se conservan con sus fechas. Las propuestas de habilitación y diseño descritas como pendientes en esos antecedentes quedaron resueltas por FUE-011 y la implementación del PR #11. No sustituyen este corte.


## Confirmación posterior para presentar · FUE-013

El 9/12 a las 23:23:04 Verónica confirmó que la aplicación abre la pantalla de acceso y que la etiqueta corresponde a `d36d62d`; autorizó presentar esa versión el 10/12 y mantuvo CP-007 cerrado. **No confirmó recibir el archivo privado ni iniciar sesión con las cuentas**: las diez quedan verificadas por el equipo. Pidió comprobar antes de presentar que el servicio esté activo y tener disponibles las cuentas de los perfiles. [Confirmación y pendientes](Confirmacion_presentacion_2026-12-10.md). Esta actualización no cambia el código aceptado ni acredita un ensayo o nuevas pruebas manuales.


## Repetición manual del 10 de diciembre

Se ejecutaron las cuatro tareas en un grupo nuevo del piloto publicado, con A y B, pago simulado de 350 MXN y versión d36d62d observada. A: 100 % y 70/100, constancia emitida; B: 0 % y 70/100, emisión rechazada. P-03 queda cerrado con [evidencia real y límites](../evidencias/recorrido_publicado_2026-12-10/README.md). No se repitieron manualmente concurrencia, revocación/relevo, correcciones ni reinicio. No cambia el código ni la aceptación del cliente.
