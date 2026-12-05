> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Integración de interfaces y sesiones de Gaytán

28 de noviembre de 2026. Integración de feature/interfaces-gaytan (PR #2) sobre develop c49389c. Revisión e integración: Raziel Morales Pérez.

## Resultado comprobado

- Suite actual combinada: 67 pruebas aprobadas. Incluye 40 existentes, 26 aportadas por Gaytán y una prueba nueva de las pantallas integradas.
- Suite histórica: 12 pruebas aprobadas, ejecutadas por separado. No se suman al total actual ni representan cobertura adicional de la versión de Streamlit.
- Dependencias instaladas desde requirements.txt en un entorno local aislado: Streamlit 1.67.0 y tzdata 2026.6.
- La prueba de pantallas utiliza Streamlit AppTest con los módulos reales y bases SQLite temporales. Verifica carga de las páginas, reserva del estudiante demo, pago aprobado, confirmación e importe original; registro de una sesión en su grupo; consulta desde México, Colombia y España con cambio de día; cancelación sin enlace disponible; reprogramación conservando referencia y grupo; y constancia deshabilitada.
- La sesión de prueba del 30/11/2026 a las 18:00 en Ciudad de México se muestra a las 19:00 en Bogotá y a la 01:00 del 01/12/2026 en Madrid.

## Evidencia y reproducción

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m streamlit run interfaz.py --server.address 127.0.0.1
```

En Windows se utiliza .venv\Scripts\python.exe. La suite histórica se ejecuta desde docs/antecedente_gaytan con python -m unittest discover -s tests -v.

- Suite combinada: evidencias/pruebas_integracion_gaytan_2026-11-28.txt.
- Suite histórica repetida: evidencias/pruebas_historicas_gaytan_2026-11-28.txt.
- Prueba de pantallas: ../tests/test_interfaces_integradas.py. Requiere instalar requirements.txt; sin Streamlit se omite explícitamente.
- Prototipo Figma: https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=2-332&starting-point-node-id=2%3A332

## Límites y pendientes

El resultado de AppTest no sustituye una revisión visual en navegador ni confirma las conexiones de Figma. La interfaz usa identidades ficticias, no autenticación real. Las sesiones se conservan en una base de demostración separada, vinculadas por identificador de grupo; todavía no existe integridad referencial entre ambas bases ni conexión académica.

Asistencia, evaluación, cierre, correcciones autorizadas y emisión o rechazo de constancias requieren la aportación de Arteaga y sus pruebas de integración. El aviso de sesión cancelada no demuestra todavía su exclusión del cálculo académico. El enlace externo de prueba no acredita una videoconferencia real. No se declara validación ni aceptación de este incremento por la clienta.

## Uso de IA

Se utilizó ChatGPT (OpenAI) como apoyo para revisar el código, preparar la prueba de integración de pantallas y redactar el registro de resultados. Los resultados se obtuvieron ejecutando las pruebas; no se dedujeron de su código.
