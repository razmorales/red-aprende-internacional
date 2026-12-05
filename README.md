# Red Aprende Internacional

Piloto web de gestión de capacitación para Ciudad de México, Bogotá y Madrid. Universidad Tecnológica de la Mixteca · Ingeniería de Software · **502-B, equipo III**.

## Empezar aquí

| Consultar | Acceso |
|---|---|
| Las tres entregas y sus documentos | [Índice de entregas](entregas/README.md) |
| Aplicación publicada para el piloto | [Abrir Red Aprende Internacional](https://red-aprende-internacional-3bp8eub5w7ldjecb8duslw.streamlit.app/) |
| Prototipo: cuatro recorridos | [Figma](https://www.figma.com/proto/tUi9McwlIkP7Bf9GTXhFOg/Red-Aprende-Internacional---Equipo-III?node-id=35-458) |
| SRS y documento compartido | [Documento de trabajo](https://docs.google.com/document/d/1GEitF_KFj9-gHPolN_PtgmkuqZyHBR3T0ByCuYxL9qg/edit) |
| Estado, evidencias y pendientes | [Corte del 5 de diciembre](docs/validacion/ESTADO_ACTUAL.md) |
| Instalación y uso | [Guía de ejecución](docs/usuario/EJECUCION.md) |
| Documentación e informes individuales | [Índice de documentación](docs/README.md) |

## Qué hace el piloto

| Tarea seleccionada | Recorrido completo |
|---|---|
| T1. Inscripción y pago simulado | Identificarse, consultar grupo/precio/moneda, reservar y registrar el resultado del pago, conservando cupo e historial. |
| T2. Sesiones y horarios | Programar, consultar en las zonas de los tres países y cancelar o reprogramar con trazabilidad. |
| T3. Registro y cierre académico | Registrar asistencia y evaluación, revisar requisitos, cerrar y tramitar correcciones autorizadas. |
| T4. Constancias | Comprobar cierre y mínimos, emitir o rechazar con motivo, consultar y descargar el PDF vigente. |

La publicación de cursos, la apertura de grupos y las cuentas ficticias son precondiciones de estos cuatro recorridos. Los pagos son **simulados**: no se realizan cobros, devoluciones ni conversiones de moneda.

## Estado comprobado

El acta 1.1 y el avance de construcción fueron aceptados por Verónica. Esa aceptación **no equivale a la aceptación final del producto**. La evidencia y las observaciones aún abiertas están en el [registro de validación](docs/validacion/ESTADO_ACTUAL.md).

La adaptación a PostgreSQL está en el [PR #9](https://github.com/razmorales/red-aprende-internacional/pull/9). Su laboratorio de GitHub Actions aprobó **144 pruebas PostgreSQL**, ocho escenarios funcionales, dos cargas y una restauración de respaldo. La regresión SQLite del mismo laboratorio aprobó 143 pruebas; cinco específicas de PostgreSQL se omitieron al usar SQLite. Son ejecuciones distintas y **no se suman**. Los tiempos de laboratorio no representan la latencia del servicio público.

El 5 de diciembre se comprobaron el acceso del estudiante y la consulta de inscripción y constancias en la aplicación publicada. La verificación completa del despliegue, la persistencia tras reinicio y la aprobación final se registrarán con su propia evidencia; no se dan por concluidas con una pantalla de inicio.

## Estructura

```text
entregas/          Tres etapas, documentos y estado de cada entrega
app/               Reglas, acceso, persistencia e interfaces
interfaz.py        Entrada local (SQLite o PostgreSQL)
streamlit_app.py   Entrada de publicación (PostgreSQL obligatorio)
tests/             Pruebas de módulos e interfaces
examples/          Datos ficticios, escenarios, carga y respaldo
docs/              Guías, alcance, validación y antecedentes
.github/workflows/ Verificación automatizada aislada
```

Los documentos anteriores conservan su ruta para no romper enlaces enviados a la clienta. El índice distingue los cortes históricos del estado actual. Las bases, contraseñas, secretos, respaldos y entornos locales no se publican.

## Ejecutar y colaborar

Usamos Python 3.12, Streamlit y PostgreSQL para el piloto publicado; SQLite queda disponible para desarrollo local. Sigue la [guía de ejecución](docs/usuario/EJECUCION.md). Para contribuir, revisa [CONTRIBUTING.md](CONTRIBUTING.md).

`main` conserva el corte publicado del repositorio; `develop` integra el trabajo revisado. Las ramas personales y los PR permiten seguir las aportaciones. El despliegue actual utiliza la rama indicada en el PR #9, mientras se revisa su incorporación. No se reescribe el historial.

## Equipo

- **Raziel Morales Pérez**, líder: cursos, integración, revisión con la clienta y consolidación.
- **Fabián Santiago Jiménez**: grupos, reservas, inscripciones, pagos y adaptación PostgreSQL.
- **José Ángel Gaytán Pérez**: interfaces, sesiones, horarios y prototipo.
- **Luis Antonio Arteaga Lázaro**: acceso, permisos, registro académico y constancias.

## Método y uso de IA

Seguimos el modelo en espiral de Boehm. Las cinco métricas son tiempo de respuesta, tiempo de corrección de fallos de seguridad, defectos abiertos por gravedad, porcentaje de pruebas aprobadas y satisfacción de la clienta. Sus alcances y evidencias se consultan en el [estado de calidad](docs/validacion/ESTADO_ACTUAL.md).

Se utilizó ChatGPT (OpenAI) como apoyo en entrevistas, documentación, código, pruebas y organización de evidencias. El equipo revisa el contenido y asume la responsabilidad de la versión entregada. Las copias públicas omiten la firma manuscrita; el PDF académico privado lleva la firma del líder.
