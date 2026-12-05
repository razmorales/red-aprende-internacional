> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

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


## Revisión visual posterior

Se abrió la aplicación local en navegador con una base de demostración separada. Se comprobó login, catálogo de México/Colombia/España, reserva, pago simulado aprobado de 350.00 MXN, persistencia de su consulta después de reiniciar el servidor y el aviso académico de asistencia no calculable y nota pendiente sin registros. Se detectó un defecto visual menor: el tema oscuro heredado mostraba los lugares disponibles con poco contraste sobre el fondo claro. Se fijó el tema claro del proyecto en .streamlit/config.toml y se comprobó nuevamente en navegador. No se cambiaron reglas académicas.

Capturas con datos ficticios:

- [Catálogo con contraste corregido](evidencias/visual/grupos_contraste_corregido.jpg).
- [Pago confirmado](evidencias/visual/pago_confirmado.jpg).
- [Académico sin registros](evidencias/visual/academico_sin_registros.jpg).

En Figma se recorrieron enlaces de botones del flujo Inicio → Explorar cursos → Consultar grupos → Solicitar inscripción → Simular aprobación → Consultar resultados → Consultar constancia. También se comprobó el botón «sin cupo», que muestra la ausencia de reserva y las alternativas sin lista de espera. Se observaron los nodos 2-332, 2-2, 2-30, 2-58, 2-114, 2-86, 2-142 y 2-170. El camino consultado termina en emisión bloqueada, no en una constancia emitida. La barra lateral contiene elementos visuales sin navegación comprobada; el recorrido revisado usa los botones inferiores. Esta revisión es parcial: no se declara que todas las conexiones de los 13 marcos hayan sido verificadas. La emisión real se comprueba en la aplicación mediante las pruebas autenticadas.

- [Figma: constancia bloqueada](evidencias/visual/figma_constancia_bloqueada.jpg).
- [Figma: sin cupo](evidencias/visual/figma_sin_cupo.jpg).

### Propuestas concretas para validación de Verónica

1. Administración de Sede registra que una sesión se celebró, dentro de su ámbito. Una sesión futura no puede declararse celebrada; la decisión queda en el historial. El docente registra después la asistencia. Se propone mantener esta separación para no confundir celebración de la sesión con presencia de un estudiante.
2. Para inscripciones tardías, se propone contar las sesiones celebradas desde la confirmación de la inscripción; las anteriores no generan ausencias. Sin sesiones aplicables se bloquea la constancia por asistencia no calculable. El fallback de registros antiguos a la fecha de solicitud es solo una compatibilidad técnica que también debe aclararse antes de usar datos migrados.

Ambas decisiones continúan pendientes de confirmación. El equipo puede demostrar los casos acordados usando inscripciones confirmadas antes de las sesiones. No se solicitan cambios sobre los cinco acuerdos ya confirmados el 27 de noviembre ni se registra aceptación de la clienta por adelantado.

### Guion de revisión

Comenzar por reserva, pago justo antes del vencimiento, pago en el límite, rechazo y competencia por el último lugar, como pidió Verónica. Continuar con permisos por sede, horarios/cancelación, misma operación en EUR y el recorrido académico del mismo estudiante. Mostrar resultado esperado y obtenido en cada caso y la evidencia correspondiente. El aprovisionamiento de curso y grupo se explica como paso ejecutado por funciones del sistema; todavía falta su flujo completo de formularios. Terminar solicitando observaciones y valoración de satisfacción real, sin completarla por la clienta.
