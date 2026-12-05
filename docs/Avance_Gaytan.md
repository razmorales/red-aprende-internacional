> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Avance de José Ángel Gaytán Pérez — 502-B · Equipo III

## Estado y alcance
Base: commit local e0db1e2348b88cad68bb6beba9b7285a652db616, proporcionado por el integrante. Acta 1.1 aceptada; aceptación del producto todavía pendiente. Tecnologías acordadas por el equipo: Python, Streamlit y SQLite. Se importaron 13 pantallas en Figma y se añadieron conexiones; su navegación completa y permisos de visualización quedan por confirmar.

Se implementó la interfaz de inicio, navegación, registro, consulta, cancelación y reprogramación de sesiones. Se conserva el instante UTC, la zona de sede y el identificador de la sesión original. Las sesiones canceladas ocultan el enlace en la interfaz. No se garantiza revocar un enlace externo previamente conocido. El módulo local no autentica ni valida la pertenencia de los identificadores de grupo escritos manualmente.

Se añadieron pantallas de integración que llaman los contratos reales de courses, groups, group_catalog, enrollments y payments (rama feature/grupos-fabian, ac299c2aaf0ffec696087ea897d7cd5db573fb9e, incluye cursos de Raziel). Se usa una base demo separada para esos módulos y se vinculan sesiones locales mediante el UUID del grupo. Las identidades son fijas y ficticias; la habilitación docente de la semilla es ficticia. No es autorización de producción. El estudiante demo consulta sus propias reservas e inscripciones confirmadas; Administración demo de México consulta grupos de su ámbito. Académico y Constancias muestran la dependencia pendiente, no emiten resultados ficticios. No se modifican archivos de los compañeros.

## Evidencias y resultados
Las capturas originales se encuentran en evidencias_gaytan. En Windows se observaron 11 pruebas de horarios OK (0.051 s), luego 22 pruebas totales OK (1.358 s), según las capturas 08 y 09. En el entorno de preparación se ejecutaron de nuevo las 22 originales y después 26 pruebas (22 originales y 4 nuevas del adaptador); ver salida textual. Las 4 nuevas verifican formato de moneda, filtrado de inscripciones propias y confirmadas y rechazo de otro rol en el auxiliar; no son pruebas de autenticación. Streamlit no está instalado en el entorno de preparación, por lo que no se ejecutó la nueva interfaz aquí. Posteriormente el integrante ejecutó la interfaz con la rama de Fabián incorporada en una integración temporal. No se afirma aceptación del cliente ni prueba de extremo a extremo.

| Caso propuesto | Resultado observado | Evidencia |
|---|---|---|
| CP-JA-01/02 Horarios y cambio de fecha | México 10/11 18:00, Bogotá 19:00, Madrid 11/11 01:00 | 01, 05 |
| CP-JA-03 Enlace vacío | Rechazo | 02 |
| CP-JA-04 Registro | Mensaje de éxito e ID | 03 |
| CP-JA-05 Consulta | Recuperación y equivalencia | 04, 05 |
| CP-JA-06/07 Cancelación | Estado cancelado, botón deshabilitado | 06 |
| CP-JA-08 Reprogramación | Nueva fecha 12/11 18:00 y referencia original | 07 |
| CP-JA-09 Asistencia | Pendiente de módulo académico | Sin prueba |
| CP-JA-10 Recorrido integrado parcial | Curso, grupo, reserva, pago aprobado e inscripción confirmada; consulta de sesión vinculada | 14–19 |

## Problemas y cambios
- Error de CSS fuera de la cadena Python: se corrigió y la aplicación volvió a cargar.
- ImportError de mostrar_sesiones: se reemplazó el archivo y se verificó recuperación (11 y 12).
- Enlace vacío: validación correcta, no defecto.
- GitHub 403: commit local creado, publicación pendiente de permiso de colaborador (10).
- Nuevos cambios: conexión a contratos de cursos/grupos/reservas/pagos, filtro de inscripciones del estudiante demo, vista de sesiones vinculadas, activación de claves externas en conexiones de sesiones y ruta estable para SQLite.
- Pendientes de producto: autenticar usuarios, consolidar base y esquema con el equipo, auditoría de sesiones con identidad real, celebrar sesiones y asistencia, constancias, revisar cliente y completar las pruebas integradas de extremo a extremo. La reprogramación usa cancelación previa como decisión técnica provisional.

## Uso de IA
ChatGPT (OpenAI) apoyó la generación y revisión de código, pruebas, material visual y documentación. El integrante ejecutó pruebas y compartió capturas reales. La IA ejecutó la suite local de preparación; no se atribuyen esas ejecuciones al integrante. El equipo debe revisar código, resultados, cambios, documentación y aceptación antes de firmar la entrega.

## Actualización final de evidencias
- Windows: 26 pruebas propias OK (0.588 s) y 65 pruebas conjuntas OK (5.923 s), en ejecuciones diferentes. La suite conjunta incluye módulos de compañeros.
- Recorrido parcial: catálogo, grupo Demo México A, reserva de 30 minutos, pago simulado de 350 MXN aprobado, inscripción confirmada y consulta de sesión vinculada desde estudiante demo. No se comprobó el cálculo académico ni emisión de constancias.
- Figma: 13 marcos con conexiones principales y excepciones; enlace: https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=1-719&t=0bxMYuffVUT2hBOk-1
- Historial local observado: e0db1e2, c79ecd5, 4520c1d. El merge temporal se canceló después de las pruebas; la publicación de la rama personal fue rechazada con error 403.
- Pendiente: comprobar todos los clics y permisos del prototipo, publicación, revisión con cliente e integración definitiva.
- El paquete de código adjunto se reconstruyó combinando los dos ZIP disponibles; no es una exportación verificada del último commit.


## Publicación del 28 de noviembre de 2026
Esta rama parte de develop (c49389c). Se publicó la copia reconstruida del ZIP organizado, conservando los módulos de otros integrantes. La suite de 26 pruebas de esta copia se ejecutó en el entorno local de preparación: 26 aprobadas, 0 fallidas, 0.079 s. Las pruebas combinadas del develop actual y las pantallas de Streamlit requieren una nueva ejecución. Los registros de texto y recursos conceptuales SVG sí se incluyen; las capturas PNG originales no se publican en este repositorio público, para evitar divulgar datos de las pantallas o identificadores de las cuentas. Se conservan en el ZIP de entrega para revisión privada. El error 403 indicado anteriormente corresponde al historial de publicación, no al estado actual de permisos. No se declara aceptación por la clienta.
