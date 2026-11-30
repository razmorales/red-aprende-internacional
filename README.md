# Red Aprende Internacional

Proyecto de Ingeniería de Software de la Universidad Tecnológica de la Mixteca, grupo 502-B, equipo III. Piloto de capacitación con sedes en Ciudad de México, Bogotá y Madrid.

- [Revisión escrita solicitada por Verónica: ocho casos y estado del recorrido](docs/avance/Revision_escrita_Veronica_2026-11-29.pdf). Repetición del 29/11: ocho escenarios conformes y 96 pruebas de la suite aprobadas.

## Avance para revisión

La versión integrada reúne las aportaciones de los cuatro integrantes: cursos, grupos, inscripciones, reservas, pagos simulados, interfaces, sesiones, acceso por cuenta, asistencia, evaluación, cierre y constancias.

**Corte funcional comprobado: 143 pruebas aprobadas, cero fallidas y cero omitidas**, incluidos recorridos de pantallas autenticadas. La optimización del PR #6 cumple la meta local de reserva: P95 de 145.212 y 146.774 ms en dos repeticiones independientes, frente a 1,000 ms. La aceptación del acta 1.1 corresponde al alcance. La aceptación de este incremento por Verónica sigue pendiente.

- [PDF del avance enviado a la primera revisión, copia pública sin firma manuscrita](docs/avance/502_B_3_Avance.pdf).
- [Documento de trabajo y SRS actualizado](https://docs.google.com/document/d/1GEitF_KFj9-gHPolN_PtgmkuqZyHBR3T0ByCuYxL9qg/edit).
- [Prototipo navegable en Figma](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=2-332&starting-point-node-id=2%3A332). 46 marcos; [índice de cuatro recorridos de prueba](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=35-458) y [actualización de Gaytán y alcance de la revisión estructural](docs/Avance_Gaytan_2026-11-29.md).
- [Informe de integración, seis escenarios y revisión visual](docs/Integracion_Arteaga_2026-11-28.md).
- [Salida de las 143 pruebas actuales](docs/evidencias/integracion_pr6/pruebas_2026-11-29.txt).
- [Índice de documentos y antecedentes](docs/README.md).

## Cuatro tareas de la demostración

| Tarea | Usuarios | Resultado de principio a fin |
|---|---|---|
| T1. Inscripción y pago simulado | Estudiante | Identificación, consulta de precio y moneda, reserva y pago; confirmación, rechazo o vencimiento con cupo consistente. |
| T2. Gestión y consulta de sesiones | Administración de Sede y estudiante | Programación, consulta en tres países, cancelación o reprogramación con referencia e historial. |
| T3. Registro y cierre académico | Docente y Coordinación de País | Asistencia y nota, revisión de registros y cierre; rechazo con detalle si falta información o autorización. |
| T4. Emisión y consulta de constancias | Administración de Sede y estudiante | Verificación de mínimos y cierre; emisión con folio o rechazo motivado; consulta del titular. |

Curso publicado, grupo abierto y cuentas aprovisionadas son precondiciones explicadas. No se cuentan como tareas adicionales. Su gestión ya dispone de formularios; se conserva la selección de cuatro tareas de esta revisión. Los seis escenarios de Verónica se verifican dentro de estas cuatro tareas.

## Ejecutar localmente

Python 3.12. Desde la raíz del repositorio:

```sh
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m examples.setup_arteaga
python -m streamlit run interfaz.py --server.address 127.0.0.1
```

El aprovisionamiento solicita una contraseña local para las cuentas ficticias nuevas. No se publica esa contraseña. Las cuentas disponibles y el guion están en [las instrucciones del piloto](docs/LEEME_ARTEAGA.md). La aplicación usa SQLite; puede configurarse otra base mediante `RAI_DB_PATH`. Las bases locales, credenciales y entornos virtuales no se suben al repositorio.

```sh
python -m unittest discover -s tests -v
```

Las pruebas usan datos ficticios y bases temporales. Los registros de 39, 40, 67, 93, 94, 96, 104, 108 y 138 pertenecen a versiones anteriores; no se suman. Las 12 pruebas del paquete inicial de Gaytán son un antecedente separado.

## Organización

| Ruta | Contenido |
|---|---|
| `app/` | Reglas del sistema, autenticación e interfaces. |
| `interfaz.py` | Inicio de la aplicación Streamlit. |
| `tests/` | Pruebas de módulos y pantallas integradas. |
| `examples/` | Aprovisionamiento y demostraciones reproducibles. |
| `docs/avance/` | PDF vigente preparado para revisión. |
| `docs/evidencias/` | Resultados, mediciones y capturas. |
| `docs/figma_gaytan/` | Recursos del prototipo. |
| `docs/alcance/` | Acta 1.1 y fuente LaTeX. |
| `output/pdf/` | Informes individuales históricos de Arteaga. |

`main` contiene el avance publicado para revisión; `develop` es la rama de integración. Las ramas personales se conservan para trazabilidad. No se reescribe el historial.

## Reglas y límites

- Mínimos del curso piloto: 80 % de asistencia y 70/100; ambos obligatorios, sin redondeo para aprobar.
- Canceladas sin ausencia ni denominador; reprogramación cuenta solo la celebrada. Sin sesiones aplicables, asistencia no calculable y constancia bloqueada.
- Reservas vigentes e inscripciones confirmadas ocupan un lugar. Al cumplir 30 minutos exactos vence la reserva; una aprobación en ese instante o después no confirma la inscripción.
- Precio ficticio fijo por grupo y moneda de sede: MXN, COP o EUR. Cada intento conserva importe y moneda. No hay conversión ni cobros reales.
- Los permisos se verifican por función, país, sede y asignación.

El equipo ya definió que Administración de Sede declara celebradas las sesiones de su sede y que, para las inscripciones tardías, se cuentan las sesiones celebradas desde la confirmación de la inscripción. Ambas decisiones están pendientes de validación por Verónica.

Pendientes declarados: respuesta de la clienta; revisión visual del PDF exportado de Drive; Figma con recorridos principales y retornos probados por Gaytán, acceso anónimo confirmado por el usuario y 102 destinos inspeccionados estructuralmente (sin afirmar clic individual de todos); rendimiento web con login; confirmar quién mantiene las habilitaciones y qué ocurre con los grupos existentes al revocar la habilitación de su docente; revisión del diseño de constancia por Verónica. La constancia vigente se descarga como PDF con validación al solicitar el archivo. El informe distingue lo observado de lo pendiente y no se presenta como servicio público terminado.

## Método y calidad

Modelo en espiral de Boehm. Cinco métricas: tiempo de respuesta, tiempo de corrección de fallos de seguridad, defectos abiertos por gravedad, porcentaje de pruebas aprobadas y satisfacción de la clienta.

El SRS actualizado contiene cinco fichas con entradas, resultados, correcciones y responsables. El rendimiento medido corresponde a módulos; el tiempo de corrección de seguridad es no calculable sin incidente fechado y la satisfacción requiere una valoración real de Verónica. No se inventan resultados para completar una tabla.

## Equipo

- Raziel Morales Pérez: cursos, integración, revisión con la clienta y consolidación.
- Fabián Santiago Jiménez: grupos, reservas, inscripciones, cupos, pagos y SRS.
- José Ángel Gaytán Pérez: interfaces, sesiones, horarios y prototipo.
- Luis Antonio Arteaga Lázaro: acceso, permisos, registro académico, constancias y seguimiento de calidad.

## Uso de IA

Se utilizó ChatGPT (OpenAI) como apoyo en entrevistas, documentación, generación y revisión de código, pruebas y organización de evidencias. Los resultados se obtuvieron mediante ejecuciones documentadas. La declaración académica se incluye en el PDF. La copia pública omite la firma manuscrita de Raziel; el documento de trabajo y la entrega privada conservan su versión correspondiente.

## Incremento de Arteaga: PDF y directorio

[Resultados, contrato para Fabián/Gaytán y pendientes](docs/ARTEAGA_PDF_DIRECTORIO_2026-11-29.md). Base develop 5d8dd8f. Descarga PDF con revalidación al pulsar, folio idempotente, invalidaciones y sustituciones; directorio mínimo de estudiantes activos y habilitación docente persistente por curso. La pantalla Usuarios y habilitaciones permite consultar y registrar con los permisos propuestos del piloto.

[Antecedente de 114 pruebas](docs/evidencias/arteaga_pdf/pruebas_pdf_directorio_2026-11-29.txt) y [muestra visual con datos sintéticos](docs/evidencias/arteaga_pdf/Constancia_PDF_Propuesta.pdf). Los resultados anteriores pertenecen a sus respectivos cortes. Diseño y autoridad de mantenimiento de habilitaciones pendientes de revisión.

## Integración conjunta de grupos, cuentas y PDF

El PR #4 conecta el trabajo de Gaytán (PR #3) y las correcciones de Fabián con el registro persistente de Arteaga. [Contrato, migración y resultados](docs/INTEGRACION_ARTEAGA_PR3_FABIAN_2026-11-29.md). La pantalla de grupos consulta la base compartida y el backend valida cuentas/habilitaciones. [Antecedente de 138 pruebas aprobadas](docs/evidencias/arteaga_pdf/integracion_pr3_fabian_2026-11-29.txt). La revisión del diseño por Verónica sigue pendiente.

## Integración más reciente

[Revisión de los PR #3, #4 y #5](docs/INTEGRACION_PR4_PR5_2026-11-29.md): estudiantes activos, habilitaciones persistentes, formularios y descarga PDF conectados. Ocho escenarios de Verónica conformes; carga de 200 operaciones sin fallos ni sobrecupos. Corte histórico: consulta cumplía y reserva aún no alcanzaba la meta. El PR #6 corrige posteriormente esa desviación.

## Optimización comprobada de reserva

[Revisión independiente del PR #6](docs/INTEGRACION_PR6_2026-11-29.md): 143 pruebas y ocho escenarios conformes; 400 operaciones en dos cargas finales sin fallos ni sobrecupos. Consulta y reserva cumplen la meta local, sin modificar durabilidad. La medición HTTP/UI y la revisión de la clienta permanecen separadas.
