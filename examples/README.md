# Ejemplos, escenarios y utilidades

Ejecutar desde la raíz del repositorio con el entorno del proyecto preparado. Estas utilidades utilizan datos ficticios; revisar su destino antes de configurar una conexión remota. El [manual](../docs/usuario/EJECUCION.md) contiene las instrucciones de operación del piloto.

| Utilidad | Propósito |
|---|---|
| [comprobacion_cierre.py](comprobacion_cierre.py) | Siete casos de cierre: CP-007 y variantes, revocación, relevo y constancias A/B en una base temporal. |
| [revision_veronica.py](revision_veronica.py) | Ocho escenarios de reserva y pago, con entradas, esperado y observado. |
| [postgres_lab.py](postgres_lab.py) | Laboratorio PostgreSQL con esquemas aislados, pruebas, escenarios, cargas y restauración. |
| [load_fabian.py](load_fabian.py) | Medición reproducible de carga y consistencia; no mide HTTP. |
| [backup_smoke.py](backup_smoke.py) | Comprobación de respaldo y restauración sobre una base de pruebas. |
| [setup_postgresql.py](setup_postgresql.py) | Preparación explícita de cuentas y datos ficticios para PostgreSQL. |
| [migrate_sqlite_to_postgres.py](migrate_sqlite_to_postgres.py) | Adaptación de una copia de datos SQLite a PostgreSQL. |
| [fixture_accounts.py](fixture_accounts.py) y [setup_arteaga.py](setup_arteaga.py) | Preparación histórica de cuentas, curso y grupos de prueba. |
| [demo_fabian.py](demo_fabian.py), [course.json](course.json) y [enable_teacher.py](enable_teacher.py) | Ejemplos iniciales de curso y habilitación. |
| [ejercicio_seguridad_cierre.py](ejercicio_seguridad_cierre.py) | Ejercicio controlado de validación; no representa un incidente real. |

Las cuentas de aplicación se entregan por privado. Las conexiones, contraseñas y archivos de respaldo quedan fuera del repositorio.
