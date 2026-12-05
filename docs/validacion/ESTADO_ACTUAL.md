# Estado actual · 5 de diciembre de 2026

## Alcance de este corte

Cuatro tareas: inscripción y pago simulado; sesiones; registro y cierre académico; constancias. Aplicación Python/Streamlit, PostgreSQL para publicación y SQLite como alternativa de desarrollo. El Figma se conserva sin cambios.

La migración PostgreSQL se integró mediante el [PR #9](https://github.com/razmorales/red-aprende-internacional/pull/9). Versión funcional de referencia: `f25ae1400f1256b1cb1f2250423118c570e64c89`; cabeza documental revisada: `0dc70e7c0976628d6d2a4f36f119f1f790095dbb`. El 5 de diciembre se fusionó en develop y se publicó en main como `90c71a5`, después del recorrido y de la comprobación de persistencia.

## Validación de la clienta

| Evidencia | Qué confirma | Qué no confirma |
|---|---|---|
| Acta 1.1 aceptada | Alcance acordado y reglas del piloto. | Aceptación final de la implementación. |
| [Verónica, 29 de noviembre: aceptación del avance](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796012961131849) | Avance integrado aceptado para esa entrega; Administración de Sede marca las sesiones celebradas; sesiones aplicables desde la confirmación de la inscripción. | Diseño final de la constancia y producto completo. |
| [Aclaración posterior](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796013225828689) | CP-007 debe continuar abierto en el seguimiento solicitado por la clienta. | No autoriza cerrarlo por decisión del equipo. |
| Consulta del 3 de diciembre | Preguntas enviadas sobre habilitaciones, revocación, alojamiento, constancia y entrega. | Al revisar ese hilo el 5 de diciembre no había respuesta nueva. |

Los enlaces de Slack requieren pertenecer al espacio. La evidencia copiada en el PDF académico permite su revisión sin depender del acceso al enlace. CP-007 cuenta con validaciones automatizadas de estudiantes inexistentes, inactivos y perfiles incorrectos; falta presentar el cierre a la clienta y obtener su conformidad. Se distingue la corrección técnica de su cierre de seguimiento.

## Pruebas comprobadas

| Entorno y corte | Resultado | Evidencia |
|---|---|---|
| SQLite, cierre de noviembre | 143 aprobadas, cero fallidas; corte anterior a la migración. | [Salida](../evidencias/cierre_2026-11-30/pruebas_f004115.txt) |
| GitHub Actions, PostgreSQL 16 | 144 aprobadas; ocho escenarios conformes; dos cargas de 200 operaciones; respaldo/restauración de 18 tablas. | [Ejecución 47014763909](https://github.com/razmorales/red-aprende-internacional/actions/runs/47014763909) · [Informe y resultados](../evidencias/postgresql_ci/2026-12-02/README.md) |
| SQLite en ese laboratorio | 143 aprobadas y cinco omitidas por ser exclusivas de PostgreSQL. | Misma ejecución de Actions. |
| Aplicación pública, 5 de diciembre | Acceso de estudiante, consulta de inscripción confirmada y bloqueo de constancia no elegible; cierre de sesión. | [Registro del despliegue](../evidencias/postgresql_publicado/README.md) |

Las suites de distintos entornos no se suman. PostgreSQL omite las cuatro pruebas específicas del bloqueo de SQLite y agrega cinco propias. Las dos cargas suman 400 operaciones en ese laboratorio; no representan tráfico real del servicio público ni una garantía de disponibilidad.

Repetición independiente del 5 de diciembre en la cabeza del PR #9: [143 aprobadas y cinco omitidas específicas de PostgreSQL](../evidencias/revision_2026-12-05/README.md). La misma cabeza cuenta con [Actions aprobado](https://github.com/razmorales/red-aprende-internacional/actions/runs/47016951482).

La sincronización posterior de documentación (`4aed01c`) también aprobó [Actions 47499739066](https://github.com/razmorales/red-aprende-internacional/actions/runs/47499739066). Se conservan [suite, escenarios, cargas y restauración](../evidencias/revision_2026-12-05/ci/README.md) para que no dependan de un artefacto temporal.

## Comprobación del despliegue completada

[Doce casos manuales](../evidencias/despliegue_2026-12-05/README.md) cubren las cuatro tareas con dos participantes del mismo grupo, descarga de una constancia y persistencia del mismo folio y pago tras reiniciar. La revisión inicial de consulta descrita arriba es un antecedente, ampliado por esta ejecución. No hay aceptación final ni medición de P95 HTTP.

## Cinco métricas

| Métrica | Evidencia y límite de interpretación |
|---|---|
| Q1 · Tiempo de respuesta | [Optimización de reserva](../INTEGRACION_PR6_2026-11-29.md): reintentos cortos y controlados del bloqueo; WAL fue una exploración, no la solución definitiva. La meta local se cumplió. Los tiempos públicos requieren medición separada. |
| Q2 · Tiempo de corrección de seguridad | [Ejercicio controlado](../evidencias/cierre_2026-11-30/seguridad_ejercicio.json): restauración y verificación de una validación alterada solo en memoria. No equivale al tiempo completo de resolución de un incidente real. |
| Q3 · Defectos abiertos por gravedad | Mantener CP-007 abierto por solicitud de la clienta y registrar los problemas nuevos con su evidencia. No afirmar cero pendientes globales basándose en una suite aprobada. |
| Q4 · Porcentaje de pruebas aprobadas | 144/144 en PostgreSQL del laboratorio citado; 143/143 ejecutadas en SQLite, cinco específicas omitidas. Reportar denominador y entorno. |
| Q5 · Satisfacción de la clienta | Aceptación escrita del avance y observaciones posteriores. No hay puntuación numérica ni aceptación final que puedan deducirse de esa respuesta. |

## Pendientes para la entrega final

- Integración PostgreSQL completada. Se conservó el historial y se usaron exclusivamente datos ficticios.
- T1–T4, descarga y persistencia tras reinicio completadas en el [recorrido publicado](../evidencias/despliegue_2026-12-05/README.md). Los casos aislados de concurrencia y permisos conservan su propio entorno.
- Obtener la respuesta sobre autoridad de habilitación docente, efecto de revocación en grupos existentes, diseño de constancia y entrega del piloto gratuito. Las decisiones propuestas no se presentan como reglas aceptadas.
- Preparar capturas reales, presentación sin internet, prueba de aceptación consolidada, manuales y PDF final con enlaces comprobados y firma privada.
- Solicitar y anexar aceptación final de la clienta. La aceptación de noviembre corresponde al avance.

## Límites del producto

Pagos y datos ficticios. Sin cobros reales, devoluciones, conversión de divisas, lista de espera, videollamadas propias ni diseñador de exámenes. El servicio gratuito no incorpora una garantía contractual de disponibilidad. Curso y grupo cuentan con formularios; las constancias se descargan como PDF con revalidación, no como texto.
