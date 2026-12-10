# Red Aprende Internacional

**Universidad Tecnológica de la Mixteca · Ingeniería de Software · Grupo 502-B · Equipo III**

Desarrollamos una aplicación web para organizar cursos, inscripciones, pagos simulados, sesiones y constancias en Ciudad de México, Bogotá y Madrid. El piloto permite seguir a un participante desde su inscripción hasta la decisión sobre su constancia, con permisos y reglas acordados con la clienta, Verónica Castillo.

## Acceso a la entrega

| Consultar | Acceso |
|---|---|
| Las tres entregas y sus documentos | [Índice de entregas](entregas/README.md) |
| Aplicación publicada para el piloto | [Abrir Red Aprende Internacional](https://red-aprende-internacional-3bp8eub5w7ldjecb8duslw.streamlit.app/) |
| Prototipo: cuatro recorridos | [Figma](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=35-458) |
| Entrega final completa | [PDF público de la tercera etapa](entregas/03_entregar_y_demostrar/502_B_3.pdf) |
| Requisitos vigentes | [SRS 1.4 y aceptación de la versión](docs/validacion/SRS_1_4_Cierre.md) |
| Estado, evidencias y pendientes | [Estado actualizado del 10 de diciembre](docs/validacion/ESTADO_ACTUAL.md) |
| Instalación y uso | [Guía de ejecución](docs/usuario/EJECUCION.md) |
| Diapositivas sin internet | [Presentación de las cuatro tareas](entregas/03_entregar_y_demostrar/presentacion/README.md) |
| Documentación e informes individuales | [Índice de documentación](docs/README.md) |

## Alcance del proyecto

| Tarea seleccionada | Recorrido completo |
|---|---|
| T1. Inscripción y pago simulado | Identificarse, consultar grupo/precio/moneda, reservar y registrar el resultado del pago, conservando cupo e historial. |
| T2. Sesiones y horarios | Programar, consultar en las zonas de los tres países y cancelar o reprogramar con trazabilidad. |
| T3. Registro y cierre académico | Registrar asistencia y evaluación, revisar requisitos, cerrar y tramitar correcciones autorizadas. |
| T4. Constancias | Comprobar cierre y mínimos, emitir o rechazar con motivo, consultar y descargar el PDF vigente. |

La publicación de cursos, la apertura de grupos y las cuentas ficticias son precondiciones de estos cuatro recorridos. Los pagos son **simulados**: no se realizan cobros, devoluciones ni conversiones de moneda.

[PDF completo de la entrega final, copia pública sin firma](entregas/03_entregar_y_demostrar/502_B_3.pdf).

## Versión aceptada y pruebas

**Verónica aceptó el piloto y cerró CP-007 el 9 de diciembre de 2026 a las 13:03:52.** La conformidad corresponde a `entrega-final-2026-12-09`, commit `d36d62d`, con pagos simulados y límites de alojamiento acordados. [Aceptación y minuta](docs/validacion/Minuta_2026-12-09.md). El corte aprobó 148 pruebas PostgreSQL y 147 ejecutadas en SQLite. La [validación vigente](docs/validacion/ESTADO_ACTUAL.md) conserva los entornos, las limitaciones y las acciones de entrega.

Como antecedente, la adaptación a PostgreSQL del [PR #9](https://github.com/razmorales/red-aprende-internacional/pull/9) se integró el 5 de diciembre con 144 pruebas PostgreSQL y 143 pruebas SQLite ejecutadas. El cierre vigente del 9 de diciembre registró 148 y 147, respectivamente. Son ejecuciones de versiones distintas; **no se suman** ni se presentan los resultados anteriores como actuales.

También se completaron [las cuatro tareas por interfaz en el piloto publicado](docs/evidencias/despliegue_2026-12-05/README.md): dos participantes, pagos ficticios, horarios, cancelación, registro y cierre, emisión y rechazo. Se descargó el PDF de la constancia y se comprobó que el folio, la inscripción, el importe y la moneda persisten después de reiniciar Streamlit. La evidencia conserva sus fechas y entornos; Verónica aceptó el expediente y las pruebas aisladas de revocación y relevo en FUE-012.

Verónica ratificó a las 23:23 del 9/12 que puede presentarse esa versión y que CP-007 permanece cerrado. Confirmó la pantalla de acceso y la etiqueta; la recepción del archivo privado y su inicio de sesión siguen pendientes. [Confirmación FUE-013 y preparación](docs/validacion/Confirmacion_presentacion_2026-12-10.md).

## Organización del repositorio

```text
entregas/          Tres etapas, documentos y estado de cada entrega
app/               Reglas, acceso, persistencia e interfaces
interfaz.py        Entrada local (SQLite o PostgreSQL)
streamlit_app.py   Entrada de publicación (PostgreSQL obligatorio)
tests/             Pruebas de módulos e interfaces
examples/          Datos ficticios, escenarios, carga y respaldo
docs/              Guías, alcance, validación y antecedentes
.github/workflows/ Verificación automatizada aislada
```

Los documentos anteriores conservan su ruta para no romper enlaces enviados a la clienta. El índice distingue los cortes históricos del estado actual. Las bases, contraseñas, secretos, respaldos y entornos locales no se publican.

Para localizar cada recurso: [módulos](app/README.md), [pruebas](tests/README.md), [ejemplos de ejecución](examples/README.md), [evidencias por corte](docs/evidencias/README.md) y [validación vigente](docs/validacion/README.md). El [documento anterior de Drive](https://docs.google.com/document/d/1GEitF_KFj9-gHPolN_PtgmkuqZyHBR3T0ByCuYxL9qg/edit) se conserva como antecedente de trabajo; el PDF de esta entrega y el SRS 1.4 son las referencias actuales.

## Ejecución y colaboración

Usamos Python 3.12, Streamlit y PostgreSQL para el piloto publicado; SQLite queda disponible para desarrollo local. Sigue la [guía de ejecución](docs/usuario/EJECUCION.md). Para contribuir, revisa [CONTRIBUTING.md](CONTRIBUTING.md).

`main` conserva el corte publicado del repositorio; `develop` integra el trabajo revisado. Las ramas personales y los PR permiten seguir las aportaciones. El despliegue conserva `feature/despliegue-postgresql-fabian`, cuya implementación ya está integrada; se mantiene esa rama para no interrumpir el piloto. No se reescribe el historial.

## Equipo

- **Raziel Morales Pérez**, líder: cursos, integración, revisión con la clienta y consolidación.
- **Fabián Santiago Jiménez**: grupos, reservas, inscripciones, pagos y adaptación PostgreSQL.
- **José Ángel Gaytán Pérez**: interfaces, sesiones, horarios y prototipo.
- **Luis Antonio Arteaga Lázaro**: acceso, permisos, registro académico y constancias.

## Método y uso de IA

Seguimos el modelo en espiral de Boehm. Las cinco métricas son tiempo de respuesta, tiempo de corrección de fallos de seguridad, defectos abiertos por gravedad, porcentaje de pruebas aprobadas y satisfacción de la clienta. Sus alcances y evidencias se consultan en el [estado de calidad](docs/validacion/ESTADO_ACTUAL.md).

Se utilizó ChatGPT (OpenAI) como apoyo en entrevistas, documentación, código, pruebas y organización de evidencias. El equipo revisa el contenido y asume la responsabilidad de la versión entregada. Las copias públicas omiten la firma manuscrita; el PDF académico privado lleva la firma del líder.


### Demostración actualizada del 10 de diciembre

[Recorrido manual nuevo y capturas](docs/evidencias/recorrido_publicado_2026-12-10/README.md): cuatro tareas completas sobre d36d62d, mismo grupo con A y B, pago simulado de 350 MXN y constancia real descargada. [Diapositivas sin conexión](entregas/03_entregar_y_demostrar/presentacion/502_B_3_Diapositivas.pdf). Se mantienen los límites y las excepciones aisladas documentadas.
