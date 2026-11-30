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

## Actualización del prototipo compartido (29/11/2026)
- [Prototipo Figma, inicio del recorrido](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=2-332&starting-point-node-id=2%3A332).
- Página 3: 18 marcos, incluidos los cinco añadidos: creación de grupo (31:2), precio y apertura (31:34), registro académico aprobatorio (31:66), constancia PDF (31:98) y vista previa (31:130).
- Se verificaron estructuralmente los destinos de las conexiones nuevas: inicio → gestionar grupos → borrador → precio y apertura → selección → reserva/pago → sesiones → registro académico → constancia → vista previa. Se conservaron los casos de grupo lleno, pago rechazado, reserva vencida, sesión cancelada y constancia bloqueada.
- En el apartado 5.7 del documento compartido de Drive se incorporaron tres capturas de Figma y la descripción del avance; la escritura fue confirmada, queda pendiente comprobar la maquetación final. No se publican capturas privadas en este repositorio.
- El prototipo usa datos ficticios: no ejecuta reglas de negocio ni descarga un PDF real. La aplicación integrada sí implementa grupos, habilitaciones persistentes y descarga PDF autorizada. El diseño gráfico permanece propuesto, pendiente de revisión de Verónica.
- Pendientes de comprobación: recorrido manual en modo presentación y acceso anónimo al enlace. La revisión estructural no acredita todos los clics ni permisos públicos.

## Corte funcional integrado
El PR #3 quedó incorporado a la integración posterior. El [informe del PR #6](INTEGRACION_PR6_2026-11-29.md) registra 143 pruebas aprobadas y ocho escenarios conformes. No se suman cortes históricos ni se atribuye una nueva ejecución a esta actualización documental. El mecanismo provisional de habilitaciones del PR #3 fue sustituido por el registro persistente en la integración; quedan pendientes las decisiones de negocio y la aceptación de Verónica. Esta actualización no modifica código.

## Uso de IA en el cierre documental
ChatGPT (OpenAI) apoyó la edición del Figma compartido, la inspección estructural de enlaces y la actualización documental. La validación manual y la revisión del equipo siguen pendientes.

## Cobertura adicional de las cuatro tareas seleccionadas

Se compararon el README, las tareas del documento compartido, [los ocho escenarios RV-01 a RV-08](evidencias/integracion_pr6/casos_veronica_2026-11-29.json) y [la salida de 143 pruebas](evidencias/integracion_pr6/pruebas_2026-11-29.txt). Se añadieron 16 marcos a los 18 existentes (34 en total), incluyendo un índice de recorridos. Los 42 enlaces internos nuevos fueron inspeccionados: todos apuntan a nodos existentes y no se detectaron elementos fuera de los límites de los marcos nuevos. La comprobación no equivale a clics manuales ni a una prueba de acceso anónimo.

[Índice de recorridos T1–T4](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=35-458)

| Tarea | Marcos de entrada | Cobertura añadida | Evidencia funcional de referencia |
|---|---|---|---|
| T1. Inscripción y pago | 35:2 | Último cupo, límite exacto, duplicado y moneda en dos perfiles | RV-01 a RV-08; test_enrollments y test_payments |
| T2. Gestión y consulta de sesiones | 35:123 | Programación, cancelación, reprogramación y restricción de sede | test_sesiones, test_academics y test_inscripcion_pago_sesion_cancelacion_y_reprogramacion |
| T3. Registro y cierre académico | 35:218 | Captura, cierre, rechazo por registro faltante y corrección autorizada | test_academics y test_academic_screens_emit_reject_and_correct_after_closure |
| T4. Emisión y consulta de constancias | 35:339 | Emisión administrativa, consulta del titular, rechazo e invalidación | test_certificate_download, test_academics y test_mismo_estudiante_desde_inscripcion_hasta_constancia |

Curso publicado, grupo abierto y cuentas aprovisionadas siguen siendo precondiciones, no nuevas tareas. Se incorporaron cinco capturas adicionales del prototipo al apartado 5.7 de Drive (índice y una por tarea); la escritura fue confirmada. No se publican capturas privadas en GitHub. El diseño PDF y las decisiones de negocio pendientes conservan su estado de revisión por Verónica. El prototipo representa los escenarios mediante datos ficticios y botones de navegación, no reproduce la concurrencia ni ejecuta las reglas; los 143 resultados corresponden a la evidencia previa, no a una nueva ejecución. Se utilizó ChatGPT (OpenAI) como apoyo en la comparación, edición e inspección estructural. Queda pendiente recorrido manual, acceso anónimo y revisión visual de la maquetación de Drive.
