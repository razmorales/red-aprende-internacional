# Descarga PDF y directorio de estudiantes y habilitaciones

## Base y alcance

Incremento preparado desde `develop` actualizado, commit `5d8dd8f8d0994bcea13020b5df6560123e2931ee`. Se conserva la rama personal `feature/luis-antonio-acceso-constancias` para proponer integración mediante PR.

Se implementan descarga PDF de constancias vigentes, consulta mínima de estudiantes existentes y activos, y registro explícito de habilitaciones por curso. El formato visual toma como base `app/certificate_pdf.py` de Gaytán, commit `9f5d1e6` de `feature/interfaces-gaytan`. Conserva sus colores y campos y añade fuentes incrustadas, ajuste de campos largos y escape del texto. Diseño propuesto para Verónica, sin firma inventada. El participante usa el nombre de usuario que ya conserva la constancia emitida; no se agrega un dato personal ficticio.

## Qué quedó implementado

- `academics.download_certificate` lee la constancia por su folio en la base, verifica el perfil y ámbito, revisa invalidación y elegibilidad actual, y produce PDF sin emitir ni cambiar folios.
- `academics.download_for_session` abre una conexión al pulsar la descarga, resuelve el token actual y repite las validaciones. El botón Streamlit usa generación diferida, nombre `.pdf` y MIME `application/pdf`. La invalidación o revocación posterior a abrir la pantalla bloquea la siguiente descarga.
- Se conserva `issue` y su idempotencia. Una sustitución conserva `previous_id`; el folio invalidado no vuelve a descargarse desde el sistema.
- La página **Usuarios y habilitaciones** permite a personal autorizado buscar estudiantes activos. Devuelve únicamente identificador, nombre de usuario y país, sin hashes, contraseñas ni tokens.
- Dirección puede registrar y revocar habilitación docente por curso desde esa página. Se conserva quién cambió, el valor anterior, nuevo y fecha. Ese permiso de mantenimiento es una propuesta del piloto, pendiente de revisión del equipo y la cliente.
- Un docente debe ser una cuenta docente activa y tener una habilitación explícita vigente para el curso. Ser activo, tener otro perfil o estar habilitado en otro curso no satisface la condición.
- Las tablas se agregan sin borrar usuarios ni asignaciones anteriores. No se crean habilitaciones implícitas para cuentas o grupos existentes. El aprovisionamiento de demostración registra expresamente su docente para su curso y conserva una revocación ya registrada.

## Contrato para Fabián y Gaytán

Usar la identidad obtenida con `auth.resolve`, nunca un perfil enviado por el navegador. La conexión compartida se abre con `academics.connect`.

```python
from app import user_directory

students = user_directory.list_active_students(db, actor, query='nombre')
selected = user_directory.require_active_student(db, actor, student_id)
teachers = user_directory.list_enabled_teachers(db, actor, course_id)

# En groups.create, conservar sus permisos y transacciones.
teacher_is_enabled = lambda cid, tid: user_directory.teacher_is_enabled(db, cid, tid)
```

`list_active_students` es una búsqueda de participantes potenciales, incluso si residen en otro país. No concede permiso para modificar sus inscripciones. `require_active_student` rechaza cuenta inexistente, inactiva o de otro perfil. Fabián debe aplicar esta validación donde admita seleccionar estudiantes por identificador. Los flujos actuales de estudiante autenticado mantienen su validación de sesión.

El nuevo registro es persistente. La variable provisional `RAI_TEACHER_COURSES` de la rama de Gaytán no se importa automáticamente ni reemplaza el registro: hay que registrar las habilitaciones acordadas. Al integrar su pantalla de grupos, cambiar su consulta por `list_enabled_teachers(db, actor, course_id)` y su callback por `teacher_is_enabled`. La prueba `test_group_callback_rejects_active_without_grant_then_accepts_granted` verifica el contrato real con `groups.create`. Conectar esta consulta con la pantalla de grupos de Gaytán sigue pendiente de integración conjunta.

El renderizador `render_pdf` es interno y solo representa un registro ya emitido. Las pantallas deben usar `download_for_session` para descargar y no invocar el renderizador con datos recibidos del cliente. La descarga diferida abre su propia conexión; no conserva la conexión SQLite cerrada del render de Streamlit.

## Reproducción y resultados

```bash
python -m pip install -r requirements.txt
python -m examples.setup_arteaga
python -m streamlit run interfaz.py --server.address 127.0.0.1
python -m unittest discover -s tests -v
```

Entorno observado: Python 3.12.14, SQLite 3.53.1, Streamlit 1.67.0, ReportLab 4.4.9 y pypdf 6.21.4. El corte inicial de develop tenía 96 pruebas aprobadas. Este incremento tiene 114 pruebas ejecutadas y aprobadas, sin fallidas ni omitidas. No se suman ambos cortes.

Evidencia completa en `docs/evidencias/arteaga_pdf/pruebas_pdf_directorio_2026-11-29.txt`. La muestra `Constancia_PDF_Propuesta.pdf` contiene datos sintéticos con folio `DEMO-PROPUESTA-001`, se generó con el renderizador para revisar el diseño y no representa una emisión académica real. Se inspeccionaron la muestra y el caso de nombre largo renderizados en PNG. Las pruebas del servicio sí parten de una constancia emitida por las reglas académicas.

| Caso | Resultado esperado | Resultado observado |
|---|---|---|
| Emitir y descargar de nuevo | PDF con el mismo folio; una constancia activa | Cumplido. Se analiza el contenido PDF y el conteo de registros. |
| Descargar desde otra sede o estudiante ajeno | Rechazo sin entregar PDF | Cumplido. |
| Corrección autorizada | Folio anterior invalidado; nuevo vinculado al anterior | Cumplido. Descarga anterior rechazada y sustituta descargable. |
| Invalidar tras abrir la pantalla | Generación diferida vuelve a revisar la base | Cumplido. Callback preparado antes de invalidar se rechaza después. |
| Cerrar sesión tras abrir la pantalla | Token revocado bloquea la descarga | Cumplido. |
| Reprobar y no tener constancia | Bloqueo de emisión y descarga | Cumplido; se conservan pruebas académicas anteriores. |
| Buscar estudiante | Solo cuentas existentes, activas y de perfil estudiante | Cumplido; salida sin datos de credenciales. |
| Docente activo sin habilitación | No elegible para crear grupo del curso | Cumplido. Habilitar expresamente permite crear mediante el callback real. |
| Habilitación en otro curso, inactividad o cambio de perfil | No habilitado en el curso consultado | Cumplido. |
| Registrar y revocar | Historial e idempotencia; sin permisos no cambia | Cumplido. |
| Pantalla de directorio | Dirección registra; Coordinación consulta; búsqueda de estudiantes | Cumplido con AppTest. |

## Cambios del SRS y pendientes

Se amplía RF-LA-003 con descarga PDF y se conserva el cálculo, cierre y emisión definidos por FUE-007/FUE-008. Nuevas fichas propuestas RF-LA-005, DAT-LA-002 y PER-LA-001 se incluyen en `SRS_ARTEAGA.md` con criterios y pruebas. La habilitación se distingue de la cuenta activa; no se supone que una asignación previa demuestre una habilitación formal.

Quedan pendientes la revisión cruzada, revisión del diseño por Verónica, validación de quién mantiene las habilitaciones, adaptación de la pantalla de grupos de Gaytán al registro persistente y aplicación por Fabián de la consulta/validación en sus entradas administrativas. Revocar una habilitación afecta la elegibilidad del callback; la política de sustitución del docente de un grupo ya existente requiere acuerdo y no se inventa en este incremento.

## Uso de IA

Se utilizó ChatGPT (OpenAI) para revisar develop y la propuesta de Gaytán, generar y revisar código y pruebas, ejecutar las comprobaciones y redactar documentación. Se reutilizó el diseño de Gaytán como base identificada, sin atribuirle una coordinación o aceptación que no se haya registrado. La revisión del integrante, del equipo y de Verónica queda pendiente de registro.

## Corte posterior de integración conjunta

La conexión que el corte de 114 pruebas señalaba como pendiente quedó implementada y probada con la pantalla del PR #3 y las correcciones de Fabián. La consulta de grupos usa el registro persistente compartido, y reservas comprueba estudiantes existentes activos antes de modificar datos. Se unificaron ambos formatos históricos de habilitación. El corte integrado tiene 138 pruebas aprobadas. Véase `INTEGRACION_ARTEAGA_PR3_FABIAN_2026-11-29.md` para fuentes, migración, evidencia y pendientes de revisión.
