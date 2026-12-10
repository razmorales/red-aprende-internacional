> **Antecedente de integración.** Estas instrucciones describen la aportación individual de noviembre. Para ejecutar el piloto integrado y autenticado, usar la [guía vigente](usuario/EJECUCION.md) y el [estado actual](validacion/ESTADO_ACTUAL.md).

# Interfaces, horarios y sesiones — entrega individual
Rama solicitada: `feature/interfaces-gaytan`. Base de revisión: `develop`. Copia reconstruida de los dos ZIP disponibles; no es exportación exacta del último commit local. No reemplazar archivos de compañeros ni publicar bases SQLite, secretos o capturas con identificadores innecesarios.

## Ejecución en Windows (PowerShell)
Desde la raíz del repositorio:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m streamlit run interfaz.py --server.address 127.0.0.1 --server.port 8504
```
Usar Python 3.10+; conservar las dependencias del equipo y agregar Streamlit y tzdata si faltan. Abrir http://127.0.0.1:8504. La vista Sesiones funciona como laboratorio independiente; las páginas de recorrido requieren los módulos courses, groups, group_catalog, enrollments y payments del equipo. No es un servicio autenticado. No usar datos reales.

## Evidencias reproducibles
- `docs/evidencias_gaytan/pruebas_streamlit_2026-11-28.txt`: 26/26, nueva ejecución, 0.099 s.
- `docs/evidencias_gaytan/pruebas_antecedente_12.txt`: 12/12 del paquete inicial, no acumular con las 26. Para repetir: desde `docs/antecedente_gaytan`, `python -m unittest discover -s tests -v`.
- 65/65 en integración temporal anterior (Windows, 5.923 s), no representa la versión actual de develop.

## Recorrido manual propuesto sobre develop
1. Abrir Cursos y preparar datos ficticios con el botón del menú; seleccionar Estudiante demo.
2. En Grupos, seleccionar Demo México A, solicitar inscripción; en Inscripciones, simular aprobación y comprobar estado confirmado e importe original.
3. En Sesiones vinculadas, seleccionar Administración México demo y registrar una sesión en el mismo grupo el 30/11/2026 a las 18:00 con https://example.org/sesion-de-prueba.
4. Seleccionar Estudiante demo; consultar la sesión desde México (18:00), Colombia (19:00) y España (01:00 del 01/12). Cancelar desde administración y verificar el estado y enlace deshabilitado desde estudiante.
5. Reprogramar y verificar referencia original. Registrar resultados observados y capturas. La exclusión de asistencia, cierre académico y constancias requieren el módulo académico. El enlace ficticio no prueba videoconferencia real.

## Límites y entrega
Las identidades y semilla son ficticias; las bases de laboratorio están separadas. No se garantiza revocación de enlaces externos conocidos. Pendiente autenticación, integración académica, navegación completa en Figma y repetición sobre develop actual. Streamlit no está instalado en el entorno de preparación, por lo que no se ejecutaron aquí las pantallas. No declarar aceptación de la clienta.
Figma: https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=1-719


## Publicación del 28 de noviembre de 2026
Esta rama parte de develop (c49389c). Se publicó la copia reconstruida del ZIP organizado, conservando los módulos de otros integrantes. La suite de 26 pruebas de esta copia se ejecutó en el entorno local de preparación: 26 aprobadas, 0 fallidas, 0.079 s. Las pruebas combinadas del develop actual y las pantallas de Streamlit requieren una nueva ejecución. Los registros de texto y recursos conceptuales SVG sí se incluyen; las capturas PNG originales no se publican en este repositorio público, para evitar divulgar datos de las pantallas o identificadores de las cuentas. Se conservan en el ZIP de entrega para revisión privada. El error 403 indicado anteriormente corresponde al historial de publicación, no al estado actual de permisos. No se declara aceptación por la clienta.
