# Revisión de integración · 5 de diciembre de 2026

## Suite repetida

Ejecutada por Raziel con apoyo de Codex sobre `0dc70e7c0976628d6d2a4f36f119f1f790095dbb` (rama del PR #9), Python 3.12. Comando: `python -m unittest discover -s tests -v`.

Resultado: 148 descubiertas; 143 aprobadas, cinco omitidas por requerir PostgreSQL; cero fallos y errores; 42.371 segundos. [Salida íntegra](sqlite.txt). Este resultado pertenece a la rama PostgreSQL en revisión, no se atribuye a main antes de su integración.

## PostgreSQL

Se comprobó la ejecución aprobada de la misma cabeza en [GitHub Actions, 47016951482](https://github.com/razmorales/red-aprende-internacional/actions/runs/47016951482): regresión SQLite, laboratorio PostgreSQL, carga y respaldo/restauración completados. El corte funcional anterior `f25ae14` dispone de [evidencia conservada](../postgresql_ci/2026-12-02/README.md). Entre ese corte y `0dc70e7` solo cambiaron documentación y evidencias, sin cambios funcionales.

La sincronización documental se volvió a comprobar el 5 de diciembre en [Actions 47499739066](https://github.com/razmorales/red-aprende-internacional/actions/runs/47499739066): resultado aprobado y [artefactos conservados](ci/README.md).

## Navegador: piloto publicado

Se inició sesión con la cuenta ficticia estudiante_a, se consultaron Inscripciones y Constancias y se cerró sesión. La interfaz mostró una inscripción confirmada existente y un intento aprobado por 350.00 COP. En Constancias, el grupo Piloto CO mostró asistencia no calculable (0 sesiones celebradas aplicables), calificación pendiente y grupo sin cierre: no ofreció una emisión elegible.

La revisión fue de consulta, sin modificar inscripciones ni registros académicos. No constituye ejecución nueva de T1–T4, comprobación de dos reservas simultáneas, descarga de una constancia emitida o prueba de persistencia tras reinicio. Las páginas tardaron en completar la carga; no se registró una medición de latencia válida.

## Organización y enlaces

Se revisaron nueve documentos de navegación y 75 enlaces a rutas locales: ninguno roto. Las rutas originales de archivos PDF e informes se conservaron para no romper referencias previas. Las credenciales y la conexión privada no se incluyeron en los archivos.
