# Integración de acceso y recorrido académico

28 de noviembre de 2026. Base: develop 5372c81. Aportación de Arteaga: feature/luis-antonio-acceso-constancias, commit 80b77d5. Revisión e integración: Raziel Morales Pérez.

## Resultado de la revisión

La aportación original aprobó 94 pruebas. Tras precisar los mensajes de cierre y corregir la fecha local por defecto al reprogramar, la suite integrada aprueba 96 pruebas: cero fallidas y cero omitidas. Incluye tres pruebas de pantallas con Streamlit AppTest y bases temporales.

Se comprobó acceso por cuenta con permisos resueltos desde el servidor, asistencia y calificación, cierre por país, emisión y rechazo de constancias, correcciones autorizadas e invalidación y sustitución vinculada de constancias. Las sesiones y los registros académicos usan la misma base de datos. Las 12 pruebas históricas de Gaytán permanecen como antecedente separado, sin sumarlas al total actual.

## Escenarios solicitados por Verónica

| Escenario | Resultado esperado | Resultado observado y evidencia automatizada |
|---|---|---|
| Recorrido del mismo estudiante | Conservar estudiante y grupo desde inscripción hasta constancia; pago aprobado; cierre y criterios satisfechos | Aprobado en test_mismo_estudiante_desde_inscripcion_hasta_constancia. Dos estudiantes del mismo grupo: A con 100 % y 70/100 obtiene constancia; B con 0 % y 70/100 es rechazado. A vuelve a entrar y consulta su constancia. Curso y grupo se preparan mediante el aprovisionamiento por funciones del sistema; no se demuestra aún toda su configuración mediante formularios. |
| Dos solicitudes al último lugar | Solo una reserva, sin sobrecupo; confirmar sin ocupar un segundo lugar | Aprobado en test_concurrent_last_seat y test_approval_confirms_same_seat. Se conserva la prueba del límite exacto y de un microsegundo antes. |
| Permisos entre sedes | Administración modifica cupo propio; otra sede rechazada sin cambios; Dirección consulta | Aprobado en test_admin_other_site_cannot_modify_and_data_unchanged y las pruebas de ámbito de grupos. Usuarios con identidad controlada por las pruebas; login y revocación se verifican adicionalmente en test_auth.py. |
| Tres horarios, cancelación y reprogramación | Mismo instante y cambio de fecha; cancelada sin acceso ni ausencia; reprogramada cuenta una vez | Pantallas aprobadas en test_inscripcion_pago_sesion_cancelacion_y_reprogramacion. Cálculo 4/4 = 100 % y después 4/5 = 80 % en test_cancelled_not_absence_and_rescheduled_counted_once. Sin sesiones celebradas se bloquea la constancia. |
| Importe y moneda originales | Pago conserva importe y moneda; estudiante y sede consultan la misma operación | Aprobado en test_payment_snapshot_and_two_profiles. El recorrido de pantallas muestra 350.00 MXN. La comprobación de 45.50 EUR para Madrid permanece en las evidencias previas de pagos, no se atribuye a la prueba de pantalla en MXN. |
| Emisión y rechazo | Cumplimiento de ambos umbrales; folio único; motivo concreto del rechazo | Aprobado en test_two_students_and_idempotent_certificate, test_grade_below_threshold_rejected y pruebas de pantallas. Emisiones concurrentes devuelven un solo folio. |

Estos resultados son verificaciones automatizadas locales, no aceptación de la clienta ni demostración visual presencial. Cada nombre de prueba se localiza en tests; la salida completa está en evidencias/pruebas_integracion_arteaga_2026-11-28.txt.

## Ajustes de integración

- Cierre incompleto: el mensaje ahora identifica estudiante, sesión y asistencia o calificación pendiente. Para sesiones programadas identifica nombre e ID. Se agregaron dos pruebas para verificar el rechazo sin cierre ni evento de cierre.
- Reprogramación: la fecha sugerida corresponde a la zona de la sede, en lugar de tomar directamente el día UTC.
- Se corrigieron mensajes de la interfaz que todavía pedían seleccionar una identidad ficticia, aunque ahora se utiliza login.

## Preparación

```sh
python -m pip install -r requirements.txt
python -m examples.setup_arteaga
python -m streamlit run interfaz.py --server.address 127.0.0.1
python -m unittest discover -s tests -v
```

El aprovisionamiento solicita una contraseña local, no publicada. Se puede usar RAI_DB_PATH para una base distinta. Las pruebas usan credenciales sintéticas, bases temporales y, cuando corresponde, un reloj explícitamente controlado; no modifican registros de la base de demostración para forzar aprobaciones.

## Pendientes antes de la revisión final

- Confirmar con Verónica quién declara celebrada una sesión y cómo se computan las sesiones para incorporaciones tardías. La implementación usa Administración de Sede y la fecha de confirmación; son propuestas, no acuerdos confirmados.
- Revisar visualmente la aplicación y las conexiones de Figma, preparar capturas o video y realizar la revisión con la clienta.
- Definir el diseño de la constancia: el piloto descarga texto con datos y folio.
- Repetir rendimiento con login e interfaz. Seguridad de un despliegue público, recuperación de cuentas y política de intentos siguen fuera de esta comprobación local.
- La configuración de grupos está disponible por funciones y aprovisionamiento. No se atribuye una pantalla de creación de grupos que todavía no existe.

## Uso de IA

Se utilizó ChatGPT (OpenAI) como apoyo en revisión del código, ajustes de integración, pruebas adicionales y registro de evidencias. Los resultados indicados proceden de ejecuciones reales de la suite. La aceptación del alcance 1.1 no se interpreta como aceptación de este incremento.
