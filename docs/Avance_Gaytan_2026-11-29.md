# Incremento de Gaytán — grupos y constancia PDF (29/11/2026)
Base: develop 5d8dd8f. No se modifican las reglas de Fabián ni de Arteaga.
## Ejecución
Instalar dependencias: `python -m pip install -r requirements.txt`. Ejecutar `python -m streamlit run interfaz.py`.
Usar cuentas ficticias aprovisionadas mediante el mecanismo existente. Configurar del lado del servidor la variable RAI_TEACHER_COURSES como JSON con claves ID de curso publicado y valores listas de ID de docentes explícitamente habilitados. Ejemplo de formato (no IDs reales): {"id-curso":["id-docente"]}. Sin autorización configurada no se permite crear grupos. Este mecanismo provisional requiere acuerdo con Fabián; no supone que todo docente activo esté habilitado.
Coordinación: seleccionar curso, docente, nombre y cupo, crear borrador. Dirección: fijar precio ficticio. Coordinación: confirmar apertura. Administración: conserva modificación de cupo. Validaciones delegadas a groups.py.
Constancia: descarga PDF de un registro autorizado y vigente; no genera folio ni altera elegibilidad. Usa student_name (actualmente nombre de usuario), course_name, group_name, issued_at e id como folio. Diseño pendiente de revisión de Verónica y Arteaga. Fecha UTC según registro; no inventa firmas.
## Pruebas
`python -m unittest discover -s tests -v`
Nuevas pruebas: test_grupos_constancia_gaytan.py. Comprobar creación, precio obligatorio, apertura, permisos, docente inactivo/no habilitado, cupo inválido, formato PDF, invalidación y datos incompletos.
Estado: código y pruebas preparados; ejecución conjunta pendiente de entorno con dependencias. Los SVG son propuestas de pantalla, no capturas de ejecución. Figma remoto no modificado.
