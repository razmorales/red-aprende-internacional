# Ajuste de demostración a cuatro procesos completos

Esta selección es una propuesta para acuerdo del equipo basada en las nuevas indicaciones compartidas por el integrante. No implica aceptación de Raziel o Verónica ni elimina requisitos del alcance acordado.

| Proceso | Usuarios y responsables | Inicio y término | Estado de evidencia |
|---|---|---|---|
| T1 Publicar curso y abrir grupo | Dirección y Coordinación; Raziel/Fabián | Identificación, curso y mínimos, publicación, sede/docente/precio y apertura | Requisitos RF-001/002 y permisos existentes. Comprobación continua de esta etapa por responsables pendiente. |
| T2 Inscripción y pago | Estudiante; Fabián/José Ángel | Importe/moneda visibles, reserva, pago y resultado | Recorrido de aprobación verificado por pantallas. Último cupo, rechazo y vencimiento en pruebas específicas. |
| T3 Participación y registro | Estudiante, Administración y Docente; José Ángel/Luis | Horario/enlace, estado de sesión, asistencia y nota | Recorrido académico verificado. Horarios, cancelaciones y reprogramaciones en casos separados. RF-LA-002 y RN-LA-001. |
| T4 Cierre y constancia | Coordinación, Administración y Estudiante; Luis | Registros completos, cierre, emisión/rechazo y consulta | Caso continuo del mismo grupo y estudiante aprobado. RF-LA-003/004 y RN-028-04/05. |

En cada proceso se explican usuarios, autorización, datos, interfaz, validaciones, resultado y excepción. La preparación del catálogo publicado es una precondición explícita del caso continuo de Arteaga, no una prueba por pantallas de T1.

## Registro de cambios

| Ajuste respecto a necesidad o estado anterior | Motivo y vínculo | Clasificación |
|---|---|---|
| Aprobación general a mínimos y tratamiento de cancelaciones, reprogramaciones y cero celebradas | Acta 1.1 / FUE-007, RN-LA-001 y RF-LA-003 | Evolutivo confirmado. |
| Cierre/corrección general a cierre por país y corrección autorizada aplicada por docente | FUE-008, RN-028-04/05 y PER-002/004 | Evolutivo confirmado en SRS. |
| Selector de identidades a cuentas del servidor | RF-LA-001 y PER-001 a PER-005 | Evolutivo de implementación. Configuración técnica propuesta. |
| Bases separadas a sesiones y académico conectados | DAT-LA-001 | Evolutivo técnico, con conservación de IDs. |
| Casos separados a un caso continuo del mismo estudiante | CP-LA-E2E-001 | Evolutivo de verificación ejecutado. |
| Demostración amplia a cuatro procesos completos | Nueva indicación compartida por el integrante | Propuesta pendiente de acuerdo del equipo. |
| Incorporación tardía a cómputo desde confirmación | DEC-LA-002 | Propuesta pendiente de validación de negocio. |

No se propone sustituir el objetivo ni las tecnologías del proyecto. Un cambio radical, como introducir banca real o videollamadas propias, requeriría análisis y nuevo acuerdo antes de implementarse.

## Cinco comprobaciones de calidad

1. Rendimiento, Fabián. Entrada de 20 usuarios, 100 cursos, 300 grupos y 3000 inscripciones. Registrar tiempos y fallos por operación, calcular P95 y comparar con 1000 ms. Resultados previos de módulos conservados. Repetición con acceso e interfaz pendiente.
2. Seguridad, Luis. Ejecutar operación propia/ajena, comparar datos y demostrar rechazo. Para medir tiempo de corrección se necesita detección, corrección y verificación fechadas. Control de acceso verificado; tiempo no calculable sin incidente documentado. Un ejercicio controlado debe identificarse como tal.
3. Defectos, Fabián. Registrar hallazgos, reproducción, gravedad, corrección y nueva ejecución. Consolidación del equipo pendiente. Distinguir problemas de preparación de pruebas de defectos del producto.
4. Aceptación, Luis. Comparar entradas, resultados esperados y obtenidos. La suite ejecutada registra 94/94, con fallidas, omitidas y bloqueadas en cero dentro de la ejecución. Revisión por otro integrante pendiente.
5. Satisfacción, Raziel. Demostrar las cuatro tareas, pedir valoración real de 1 a 5 y observaciones, guardar respuesta y enlace. Pendiente de Verónica. La aceptación del alcance no reemplaza esa valoración.

## Propuesta de presentación de diez minutos

Contexto/usuarios 1 minuto; cada una de las cuatro tareas 2 minutos; resultados y pendientes 1 minuto. El equipo elige presentador y prepara a cualquier integrante para explicar el proceso. La fecha aproximada alrededor del 10 de diciembre requiere confirmación del profesor.

## Evidencia y uso de IA

Las pruebas ya ejecutadas se conservan en docs/evidencias/pruebas_arteaga.txt y el caso continuo en tests/test_interfaces_integradas.py. El informe v2 no añade cambios funcionales al sistema. Se utilizó ChatGPT (OpenAI) para organizar la propuesta, redactar el registro de cambios y actualizar el informe y sus enlaces. La revisión personal y del equipo queda pendiente de registro.
