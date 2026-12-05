# Laboratorio de GitHub Actions · 5 de diciembre de 2026

Origen: [ejecución 47499739066](https://github.com/razmorales/red-aprende-internacional/actions/runs/47499739066), commit `4aed01c3d00f4263e1b4eb48ea985697e8669973`, concluida correctamente. Archivos descargados del artefacto `regresion-piloto`, conservados sin sustituir los resultados por los de otra ejecución.

- [SQLite](sqlite.txt): 143 aprobadas y cinco específicas de PostgreSQL omitidas.
- [PostgreSQL 16.16](postgresql/summary.json): 144 aprobadas; cero fallos, errores u omisiones.
- [Salida de la suite PostgreSQL](postgresql/suite.txt).
- [Ocho escenarios funcionales](postgresql/revision_veronica.json).
- [Primera carga](postgresql/carga_1.json) y [segunda carga](postgresql/carga_2.json).
- [Respaldo y restauración](postgresql/backup_restore.json): igualdad de registros de 18 tablas, constancia elegible y escritura posterior.

Datos ficticios y bases aisladas. No es una ejecución sobre Neon, una prueba manual del despliegue ni la aceptación de Verónica. La sincronización que se comprobó no cambió el código de la migración.
