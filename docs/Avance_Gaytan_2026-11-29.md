> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Incremento de Gaytán — grupos y constancia PDF (29/11/2026)
Base histórica del PR #3: develop 5d8dd8f. No se modifican las reglas de Fabián ni de Arteaga. Las instrucciones de ejecución que siguen describen aquel corte; para la versión integrada consultar el README y la documentación de integración.
## Ejecución
Instalar dependencias: `python -m pip install -r requirements.txt`. Ejecutar `python -m streamlit run interfaz.py`.
Usar cuentas ficticias aprovisionadas mediante el mecanismo existente. Configurar del lado del servidor la variable RAI_TEACHER_COURSES como JSON con claves ID de curso publicado y valores listas de ID de docentes explícitamente habilitados. Ejemplo de formato (no IDs reales): {"id-curso":["id-docente"]}. Sin autorización configurada no se permite crear grupos. Este mecanismo provisional requiere acuerdo con Fabián; no supone que todo docente activo esté habilitado.
Coordinación: seleccionar curso, docente, nombre y cupo, crear borrador. Dirección: fijar precio ficticio. Coordinación: confirmar apertura. Administración: conserva modificación de cupo. Validaciones delegadas a groups.py.
Constancia: descarga PDF de un registro autorizado y vigente; no genera folio ni altera elegibilidad. Usa student_name (actualmente nombre de usuario), course_name, group_name, issued_at e id como folio. Diseño pendiente de revisión de Verónica y Arteaga. Fecha UTC según registro; no inventa firmas.
## Pruebas
`python -m unittest discover -s tests -v`
Nuevas pruebas: test_grupos_constancia_gaytan.py. Comprobar creación, precio obligatorio, apertura, permisos, docente inactivo/no habilitado, cupo inválido, formato PDF, invalidación y datos incompletos.
Estado histórico al preparar el PR #3: código y pruebas preparados, ejecución conjunta pendiente. Los SVG son propuestas de pantalla, no capturas de ejecución.

## Antecedente histórico: actualización del prototipo compartido (29/11/2026)
- [Prototipo Figma, inicio del recorrido](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=2-332&starting-point-node-id=2%3A332).
- Página 3: 18 marcos, incluidos los cinco añadidos: creación de grupo (31:2), precio y apertura (31:34), registro académico aprobatorio (31:66), constancia PDF (31:98) y vista previa (31:130).
- Se verificaron estructuralmente los destinos de las conexiones nuevas: inicio → gestionar grupos → borrador → precio y apertura → selección → reserva/pago → sesiones → registro académico → constancia → vista previa. Se conservaron los casos de grupo lleno, pago rechazado, reserva vencida, sesión cancelada y constancia bloqueada.
- En el apartado 5.7 del documento compartido de Drive se incorporaron tres capturas de Figma y la descripción del avance; la escritura fue confirmada, en ese corte quedaba pendiente comprobar la maquetación final; véase cierre posterior. No se publican capturas privadas en este repositorio.
- El prototipo usa datos ficticios: no ejecuta reglas de negocio ni descarga un PDF real. La aplicación integrada sí implementa grupos, habilitaciones persistentes y descarga PDF autorizada. El diseño gráfico permanece propuesto, pendiente de revisión de Verónica.
- En ese corte quedaban pendientes el recorrido manual y el acceso anónimo, comprobados posteriormente. La revisión estructural no acredita todos los clics ni permisos públicos.

## Corte funcional integrado
El PR #3 quedó incorporado a la integración posterior. El [informe del PR #6](INTEGRACION_PR6_2026-11-29.md) registra 143 pruebas aprobadas y ocho escenarios conformes. No se suman cortes históricos ni se atribuye una nueva ejecución a esta actualización documental. El mecanismo provisional de habilitaciones del PR #3 fue sustituido por el registro persistente en la integración; quedan pendientes las decisiones de negocio y la aceptación de Verónica. Esta actualización no modifica código.

## Uso de IA en el cierre documental
ChatGPT (OpenAI) apoyó la edición del Figma compartido, la inspección estructural de enlaces y la actualización documental. La validación manual se realizó posteriormente; la revisión del equipo sigue pendiente.

## Antecedente histórico: cobertura adicional de las cuatro tareas seleccionadas

Se compararon el README, las tareas del documento compartido, [los ocho escenarios RV-01 a RV-08](evidencias/integracion_pr6/casos_veronica_2026-11-29.json) y [la salida de 143 pruebas](evidencias/integracion_pr6/pruebas_2026-11-29.txt). Se añadieron 16 marcos a los 18 existentes (34 en total), incluyendo un índice de recorridos. Los 42 enlaces internos nuevos fueron inspeccionados: todos apuntan a nodos existentes y no se detectaron elementos fuera de los límites de los marcos nuevos. La comprobación no equivale a clics manuales ni a una prueba de acceso anónimo.

[Índice de recorridos T1–T4](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=35-458)

| Tarea | Marcos de entrada | Cobertura añadida | Evidencia funcional de referencia |
|---|---|---|---|
| T1. Inscripción y pago | 35:2 | Último cupo, límite exacto, duplicado y moneda en dos perfiles | RV-01 a RV-08; test_enrollments y test_payments |
| T2. Gestión y consulta de sesiones | 35:123 | Programación, cancelación, reprogramación y restricción de sede | test_sesiones, test_academics y test_inscripcion_pago_sesion_cancelacion_y_reprogramacion |
| T3. Registro y cierre académico | 35:218 | Captura, cierre, rechazo por registro faltante y corrección autorizada | test_academics y test_academic_screens_emit_reject_and_correct_after_closure |
| T4. Emisión y consulta de constancias | 35:339 | Emisión administrativa, consulta del titular, rechazo e invalidación | test_certificate_download, test_academics y test_mismo_estudiante_desde_inscripcion_hasta_constancia |

Curso publicado, grupo abierto y cuentas aprovisionadas siguen siendo precondiciones, no nuevas tareas. Se incorporaron cinco capturas adicionales del prototipo al apartado 5.7 de Drive (índice y una por tarea); la escritura fue confirmada. No se publican capturas privadas en GitHub. El diseño PDF y las decisiones de negocio pendientes conservan su estado de revisión por Verónica. El prototipo representa los escenarios mediante datos ficticios y botones de navegación, no reproduce la concurrencia ni ejecuta las reglas; los 143 resultados corresponden a la evidencia previa, no a una nueva ejecución. Se utilizó ChatGPT (OpenAI) como apoyo en la comparación, edición e inspección estructural. En ese corte quedaban pendientes el recorrido manual, el acceso anónimo y la revisión visual de Drive; véase cierre posterior.

## Validación manual del prototipo — cierre del 29/11/2026

Se recorrió el prototipo en modo presentación, se documentaron los escenarios mediante capturas y se comprobó el acceso anónimo y el funcionamiento de los retornos y cancelaciones probados. Inspección estructural final: 46 marcos, 102 acciones de navegación, cero destinos inexistentes y cero marcos sin salida configurada. Los 34 marcos y 42 conexiones nuevas corresponden al corte anterior. No se afirma que los 102 enlaces se hayan pulsado individualmente.

| Recorrido o escenario | Resultado esperado | Resultado observado | Estado | Problema/corrección |
|---|---|---|---|---|
| Acceso anónimo e índice | Abrir y navegar sin permisos | Se comprobó el acceso sin sesión y a los cuatro recorridos | Conforme en prueba manual | Sin cambio de permisos |
| T1 reserva y aprobación | Madrid, 45.50 EUR, 30 min, mismo cupo | Capturas P-MAD-01, MAD-DEMO-01, confirmado, 0 disponibles | Conforme tras repetir | Antes saltaba a 350 MXN; separado escenario Madrid |
| T1 dos perfiles | Mismo pago, moneda y estado | Estudiante y Administración muestran P-MAD-01, 45.50 EUR, aprobado | Conforme visual | Se añadió consulta administrativa |
| T1 rechazo, vencimiento y límite | No confirmar, liberar cupo, conservar intento | Capturas de rechazo, vencimiento a 16:30 y límite exacto | Conforme visual | No ejecuta reloj real |
| T1 duplicado y último cupo | Rechazo duplicado; uno confirmado | Pantallas muestran rechazo y un confirmado, cero disponibles | Conforme visual | No ejecuta concurrencia |
| T1 grupo lleno y alternativa | Alternativa Madrid mismo curso | Captura 45.50 EUR, 3 lugares, original lleno; retornos confirmados | Conforme tras repetir | Antes retornaba a México; se separaron pantallas |
| T2 programación y consulta | Horario local en tres países | 10/11 18:00 México, 19:00 Bogotá, 11/11 01:00 Madrid | Conforme visual | Sin cambio |
| T2 cancelación y reprogramación | Sin acceso ni ausencia; nueva fecha y referencia | Cancelación visible; SES-MX-02 refiere SES-MX-01, 12/11 México/Bogotá y 13/11 Madrid | Conforme tras repetir | Antes mostraba fecha original; nueva pantalla |
| T2 sede ajena | Rechazo, datos intactos | Pantalla de restricción y retornos confirmados | Conforme visual | No prueba permisos reales |
| T3 captura y cierre | A 100%, B 0%, ambos 70/100; cierre por Coordinación | Capturas de captura, cierre y emisión administrativa | Conforme visual | Se precisó estado previo al cierre |
| T3 registro faltante | Identificar alumno, sesión y dato | B, SES-MX-02, asistencia faltante | Conforme tras repetir | Se añadió identificador específico |
| T3 corrección | Solicitud, autorización independiente, aplicación | COR-MX-01, 70→65, tres perfiles/pasos representados; retornos confirmados | Conforme tras repetir | Antes resumido en un marco; se separaron tres etapas |
| T4 emisión y consulta | A, mismo grupo y folio | Vista previa A, RAI-DEMO-001, 100%, 70/100; retorno confirmado | Conforme tras repetir | Antes participante distinto; vista separada y folio visible |
| T4 rechazo y sin celebradas | B no cumple; asistencia no calculable bloquea | Capturas de rechazo, asistencia no calculable y emisión bloqueada | Conforme visual | Sin ejecución real |
| T4 invalidación | Folio invalidado tras nota 65 | COR-MX-01, RAI-DEMO-001, descarga rechazada | Conforme visual | Se precisó identificador y motivo |
| PDF de Drive | Capturas legibles y enlace funcional | PDF de 114 páginas: capturas 85–89, tabla 90–91 y enlace activo al índice 35-458; apertura confirmada | Conforme documental | Una fila continúa en la página siguiente sin pérdida de contenido; acceso anónimo directo comprobado previamente |

Las capturas son evidencia de navegación conceptual con datos ficticios, no de pagos, concurrencia, permisos del backend ni generación real de constancia. Las 143 pruebas de aplicación corresponden al PR #6. El diseño de constancia y acuerdos pendientes no se consideran aceptados por Verónica. No se agregaron funciones de aplicación. Se utilizó ChatGPT (OpenAI) como apoyo en edición, revisión de capturas e inspección estructural. La navegación se comprobó manualmente.
