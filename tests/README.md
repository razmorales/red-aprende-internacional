# Pruebas del piloto

Estas pruebas comprueban funciones, permisos, interfaces, persistencia y reglas del dominio. Las [pruebas de aceptación](../docs/validacion/Cobertura_aceptacion_final.md) las relacionan con los requisitos y distinguen los entornos utilizados.

## Ejecutar en desarrollo local

Desde la raíz del repositorio, con las dependencias de [requirements.txt](../requirements.txt) instaladas:

```bash
python -m unittest discover -s tests -v
```

En el corte aceptado, SQLite descubrió 152 casos: 147 aprobados y cinco omitidos porque requieren PostgreSQL. La ejecución PostgreSQL aprobó 148 casos y excluyó cuatro pruebas específicas del bloqueo SQLite. Los resultados de ambos motores se presentan por separado.

## Localizar las comprobaciones

| Área | Archivos |
|---|---|
| Cuentas y permisos | [test_auth.py](test_auth.py), [test_user_directory.py](test_user_directory.py), [test_directory_ui.py](test_directory_ui.py) |
| Cursos y grupos | [test_courses.py](test_courses.py), [test_groups.py](test_groups.py), [test_group_catalog.py](test_group_catalog.py) |
| Reservas, cupo y pagos | [test_enrollments.py](test_enrollments.py), [test_payments.py](test_payments.py), [test_reservation_lock.py](test_reservation_lock.py) |
| Horarios y sesiones | [test_horarios.py](test_horarios.py), [test_sesiones.py](test_sesiones.py) |
| Registro, cierre y constancias | [test_academics.py](test_academics.py), [test_certificate_download.py](test_certificate_download.py), [test_grupos_constancia_gaytan.py](test_grupos_constancia_gaytan.py) |
| Integración y persistencia | [test_interfaces_integradas.py](test_interfaces_integradas.py), [test_recorrido.py](test_recorrido.py), [test_postgresql.py](test_postgresql.py), [test_db_support.py](test_db_support.py) |

La ejecución del corte está registrada en [GitHub Actions](https://github.com/razmorales/red-aprende-internacional/actions/runs/48340639859) y en las [salidas conservadas](../docs/evidencias/cierre_2026-12-09/README.md). Las pruebas aisladas no son una medición de respuesta HTTP de la aplicación pública.
