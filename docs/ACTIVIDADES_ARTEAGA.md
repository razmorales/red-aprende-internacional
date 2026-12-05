> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Actividades y cambios de Luis Antonio

| Tarea | Responsable | Estimación inicial propuesta | Estado | Dependencia |
|---|---|---|---|---|
| Acceso por cuenta y permisos | Luis Antonio | 2 horas | Implementada y probada localmente | Identificadores y perfiles compartidos |
| Asistencia y calificación | Luis Antonio | 2 horas | Implementada y probada localmente | Sesiones y confirmación de inscripción |
| Cierre, constancias y correcciones | Luis Antonio | 3 horas | Implementada y probada localmente | Reglas FUE-007 y FUE-008 |
| Pruebas, documentación y métricas | Luis Antonio | 2 horas | Evidencia local preparada | Revisión cruzada y mediciones de los responsables |
| Publicación e integración | Luis Antonio y Raziel | 1 hora | Rama publicada; integración pendiente | Revisión del equipo antes de integrar |

Las estimaciones son propuestas de planificación, no horas trabajadas medidas.

## Problemas encontrados y correcciones

- El recorrido anterior permitía escoger identidades ficticias desde un selector. Se reemplazó por cuentas locales, contraseña derivada con sal y token revocable. Las operaciones reciben el perfil obtenido del servidor.
- Las sesiones se almacenaban en una base distinta de las inscripciones. Se integraron en la base compartida y se agregó importación opcional que conserva identificadores y rechaza conflictos.
- Los casos de pantalla anteriores dependían del selector de perfiles. Se actualizaron para entrar y cerrar sesión con cuentas reales del piloto.
- Se agregaron controles de cierre, prohibición de nuevas inscripciones tras el cierre, historial atómico, autorización de correcciones y emisión idempotente.
- Durante la ejecución se corrigieron entradas de prueba de asistencia, que deben usar valores booleanos, y la ubicación de los casos de concurrencia y migración en la fixture académica. Los resultados definitivos se encuentran en el informe de pruebas.
- La integración de GitHub devolvió 403 al crear la rama. Después de actualizarse los permisos se creó la rama y se publicaron los tres commits preparados.

## Riesgos y pendientes del equipo

Revisión por otra persona, consistencia con Figma, validación de propuestas de cuentas y sesiones, incorporación tardía, medición de rendimiento y revisión con Verónica. Los permisos remotos quedaron resueltos; sigue pendiente la revisión antes de integrar. No se realizó ninguna modificación manual de registros para hacer pasar las pruebas. Los escenarios usan datos ficticios y relojes de prueba declarados.

## Uso de IA

Se utilizó ChatGPT (OpenAI) para analizar la asignación y la base del repositorio, generar y revisar módulos Python, preparar pruebas automatizadas, ejecutar comprobaciones y redactar propuestas de actualización del SRS y las métricas. Los resultados corresponden a ejecuciones automatizadas observadas. La revisión personal del integrante, la revisión cruzada del equipo y la revisión de la cliente permanecen pendientes de registro.
