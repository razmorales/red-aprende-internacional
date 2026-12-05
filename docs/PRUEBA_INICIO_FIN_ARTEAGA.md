> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Prueba del mismo estudiante de inicio a fin

Caso `test_mismo_estudiante_desde_inscripcion_hasta_constancia` en `tests/test_interfaces_integradas.py`.

## Precondiciones declaradas

Base SQLite temporal vacía, cuentas ficticias, curso publicado y grupo de México preparado por el aprovisionamiento del piloto. El reloj de inscripción y pago se fija en 1 de noviembre de 2026 UTC. La sesión se programa para el 5 de noviembre, después de la confirmación. Las cuentas y el catálogo son la preparación; inscripciones, pagos, sesión y registros académicos se crean durante la prueba mediante las pantallas Streamlit.

## Ejecución continua

1. Estudiante A inicia sesión, elige el grupo, solicita su inscripción y aprueba el pago simulado de 350.00 MXN.
2. Repetir el flujo del estudiante B en el mismo grupo, con otro inicio de sesión y otro pago aprobado.
3. Administración de México registra una sesión vinculada al mismo grupo y la marca celebrada.
4. El docente asignado registra nota final 70 para ambos. A queda presente y B ausente.
5. Coordinación de México cierra académicamente el grupo.
6. Administración emite la constancia de A e intenta la de B. El segundo intento se rechaza por asistencia inferior al mínimo.
7. A vuelve a iniciar sesión y consulta su constancia, con la descarga disponible.

## Resultado exigido

Dos inscripciones confirmadas en el mismo grupo, una constancia para A con el mismo identificador de grupo y estudiante usados al inicio, rechazo de B por 0 % de asistencia y consulta propia de A. La prueba también comprueba ausencia de excepciones en las pantallas. No se insertan calificaciones ni constancias por SQL para preparar este recorrido.

## Ejecución reproducible

Desde la raíz del repositorio:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

El resultado real se conserva en `docs/evidencias/pruebas_arteaga.txt`. La prueba automatiza el flujo con Streamlit AppTest. La revisión por otro integrante y la demostración con Verónica siguen pendientes.
