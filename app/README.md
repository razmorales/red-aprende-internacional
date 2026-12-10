# Módulos de la aplicación

La entrada web es [streamlit_app.py](../streamlit_app.py); la interfaz compartida está en [interfaz.py](../interfaz.py). La versión aceptada del código es `entrega-final-2026-12-09`, commit `d36d62d`. Esta guía organiza sus módulos sin cambiar su funcionamiento.

| Área | Archivos principales |
|---|---|
| Identidad y permisos | [auth.py](auth.py), [user_directory.py](user_directory.py), [teacher_courses.py](teacher_courses.py) |
| Cursos, grupos y oferta | [courses.py](courses.py), [groups.py](groups.py), [group_catalog.py](group_catalog.py) |
| T1: inscripción y pago simulado | [enrollments.py](enrollments.py), [payments.py](payments.py) |
| T2: horarios y sesiones | [horarios.py](horarios.py), [sesiones.py](sesiones.py) |
| T3: registro, relevo y cierre académico | [academics.py](academics.py), [academic_ui.py](academic_ui.py) |
| T4: constancias y descarga | [certificate_pdf.py](certificate_pdf.py), [recorrido.py](recorrido.py) |
| Formularios y navegación | [group_ui.py](group_ui.py), [directory_ui.py](directory_ui.py), [interfaces.py](interfaces.py) |
| Persistencia y versión | [database.py](database.py), [version.py](version.py) |
| Presentación visual | [estilos.py](estilos.py), [presentacion.py](presentacion.py) |

Para ejecutar y usar el piloto, consultar [instrucciones y roles](../docs/usuario/EJECUCION.md). Los requisitos y límites están en el [SRS vigente](../docs/validacion/SRS_1_4_Cierre.md).
