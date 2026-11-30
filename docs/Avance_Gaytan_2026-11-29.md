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
