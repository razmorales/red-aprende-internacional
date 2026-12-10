# SRS 1.4 · Actualización de cierre

Red Aprende Internacional · 9 de diciembre de 2026. Complemento del SRS 1.3 de construcción, conservado íntegro en el anexo documental. Esta actualización incorpora las decisiones FUE-011 y la aceptación FUE-012 y prevalece sobre las propuestas pendientes de ese corte. Mantiene los identificadores anteriores; RN-DIC-01 a RN-DIC-06 son ampliaciones, no una renumeración.

## Estado de aceptación

**Piloto aceptado y CP-007 cerrado por Verónica el 9/12/2026 a las 13:03:52, hora de Ciudad de México.** La conformidad corresponde a la etiqueta `entrega-final-2026-12-09`, commit `d36d62dd1da736784e5101549563a8baaaf1729c`. Incluye pagos simulados, límites del alojamiento gratuito y evidencia aislada de revocación y relevo. [Mensaje original · FUE-012](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796843032090519) y [minuta de cierre](Minuta_2026-12-09.md). Es una actualización documental del estado, sin cambio del código aceptado ni del alcance.

## Problema, objetivo y producto

La red necesita reunir cursos, grupos, inscripciones, pagos simulados, sesiones, asistencia, evaluación y constancias que antes se consultaban por separado. El piloto permite seguir a una misma persona de principio a fin, con decisiones explicables y permisos por país, sede y grupo.

El producto es una aplicación web de Python y Streamlit. La publicación utiliza PostgreSQL en Neon; SQLite se conserva para desarrollo local. Opera con datos ficticios y pagos simulados. Las sedes organizadoras son Ciudad de México, Bogotá y Madrid. Un participante puede consultar una sesión desde otra zona horaria sin crear otra sesión de negocio.

## Alcance seleccionado

| Tarea | Inicio y resultado completo |
|---|---|
| T1 · Inscripción y pago | Identificación del estudiante, consulta del grupo, precio y moneda; reserva; respuesta del pago simulado; consulta de inscripción e intento. |
| T2 · Sesiones | Programación por Administración de Sede; consulta de fecha, hora y zona; celebración, cancelación o reprogramación; efecto en sesiones aplicables. |
| T3 · Registro y cierre | Docente asignado y habilitado registra asistencia y evaluación; Coordinación cierra al completar datos; correcciones posteriores requieren autorización e historial. |
| T4 · Constancias | Con grupo cerrado, comprobar asistencia y evaluación; emitir o rechazar con motivo; consultar y descargar el PDF vigente del mismo folio. |

Configurar el curso, abrir el grupo y aprovisionar cuentas son precondiciones; no se cuentan como tareas adicionales. Quedan fuera los cobros y devoluciones reales, conversión de divisas, lista de espera, videollamadas propias y diseñador de exámenes.

## Usuarios y permisos

| Perfil | Operaciones y límites |
|---|---|
| Dirección Internacional · PER-001 | Publica cursos, fija precios, mantiene habilitaciones por curso y consulta la red. No sustituye el permiso específico de cierre o emisión de una sede. |
| Coordinación de País · PER-002 | Crea y abre grupos, consulta habilitaciones, realiza el relevo docente y el cierre en su país; autoriza correcciones sin autoautorización. |
| Administración de Sede · PER-003 | Gestiona cupos y sesiones de su sede, registra su celebración y emite constancias elegibles. |
| Docente · PER-004 | Captura en sus grupos asignados con habilitación vigente; solicita y aplica las correcciones autorizadas que le corresponden. Una revocación bloquea nuevas capturas. |
| Estudiante · PER-005 | Reserva, consulta sus pagos simulados, sesiones y resultados; descarga sus propias constancias vigentes. No consulta datos de otro estudiante. |

La identidad procede de la sesión del servidor. La interfaz no decide el perfil ni puede eludir las comprobaciones de las funciones. Las cuentas se aprovisionan de forma controlada y se entregan por canal privado.

## Requisitos de usuario, sistema y dominio

| Nivel | Especificación y vínculo |
|---|---|
| Usuario | Consultar oferta e inscribirse; conocer horarios locales; revisar resultados y obtener una constancia cuando corresponda. Se realiza mediante T1–T4. |
| Sistema | RF-001 a RF-005: cursos, grupos, inscripción, cupo y disponibilidad. RF-LA-001 a RF-LA-004: acceso, registros académicos, constancias y autorización por ámbito. |
| Dominio | Reglas RN-028-01 a RN-028-05 y RN-DIC-01 a RN-DIC-06: vencimiento, unicidad, disponibilidad, cierre, corrección, habilitación y entrega. |

## Reglas que se mantienen

RN-028-01: la reserva dura treinta minutos exactos. Un pago aprobado en el vencimiento o después no confirma la reserva vencida. Rechazo, vencimiento o cancelación liberan cupo sin asignarlo automáticamente a otra persona. Se conserva el intento de pago original.

RN-028-02 y RN-028-03: una inscripción no ocupa dos lugares; solicitudes concurrentes al último lugar no producen sobrecupo. La disponibilidad coincide con reservas vigentes e inscripciones confirmadas. La moneda corresponde al grupo y no se convierte al cambiar de perfil.

RN-028-04: Coordinación del país cierra con sesiones resueltas y los registros completos de estudiantes confirmados. La cancelación institucional no crea una ausencia ni entra en el denominador. Para una inscripción tardía cuentan las sesiones celebradas aplicables desde su confirmación. Sin sesiones aplicables no hay asistencia calculable ni elegibilidad.

RN-028-05: la corrección después del cierre conserva el estado cerrado; requiere motivo, autorización independiente e historial. Una corrección que afecta la constancia invalida la copia anterior; la nueva conserva su referencia. La descarga vuelve a verificar vigencia.

El piloto exige al menos 80 % de asistencia y 70/100 en la evaluación. Deben cumplirse ambas condiciones, sin redondear al alza una asistencia inferior al umbral. Los criterios quedan protegidos desde la apertura de inscripciones.

## Reglas confirmadas el 8 de diciembre

RN-DIC-01: solo Dirección mantiene la habilitación por curso; debe estar vigente al confirmar una asignación. La lista mostrada en pantalla no sustituye la validación transaccional.

RN-DIC-02: revocar bloquea nuevas asignaciones y nuevas capturas del docente. No se borran calificaciones, asistencia ni eventos anteriores. Las escrituras y revocaciones se serializan dentro de las transacciones del motor.

RN-DIC-03: Coordinación del país asigna un sustituto habilitado a un grupo sin cierre académico y registra motivo, docente anterior, nuevo docente y autor de la decisión. El sustituto continúa con los datos existentes; los eventos anteriores mantienen su autor original.

RN-DIC-04: se acepta el alojamiento gratuito, con límites de recursos y posible suspensión por inactividad. Reiniciar la aplicación no elimina los registros confirmados de PostgreSQL. El manual explica reactivación, acceso y respaldo.

RN-DIC-05: el diseño de constancia fue aceptado. Incluye folio, participante, curso, grupo y fecha. Se entrega un PDF generado por la aplicación y un rechazo sustentado en los datos del otro participante.

RN-DIC-06: el informe identifica la versión exacta publicada y vincula entradas, esperado, observado y evidencia. Las cuentas se entregan por un canal privado. La aceptación del avance no es la aceptación final del piloto.

## Datos, excepciones y conservación

Se mantienen identificadores para curso, grupo, cuenta, inscripción, intento de pago, sesión, corrección y constancia. Importes en unidades menores y moneda original; instantes de sesión almacenados en UTC y presentados con zona. Las transacciones conservan consistencia ante solicitudes concurrentes.

DAT-007 / CP-007: una llamada directa con estudiante inexistente, inactivo o con otro perfil se rechaza sin crear reserva, pago ni eventos de inscripción. La comprobación técnica es conforme; **CP-007 quedó cerrado expresamente por la clienta en FUE-012**, al considerar suficientes los tres casos y sus recuentos antes y después.

Errores y límites conocidos: la interfaz del alojamiento gratuito puede tardar o desconectarse; no se midió un P95 HTTP válido. Las pruebas de carga se realizan en bases aisladas. Los datos del piloto no constituyen registros reales de certificación educativa. No hay promesa contractual de disponibilidad continua.

## Criterios de aceptación del cambio

| Criterio | Entrada | Resultado verificable |
|---|---|---|
| CA-DIC-01 | Docente sin habilitación vigente al confirmar grupo o relevo | Rechazo sin reasignación. |
| CA-DIC-02 | Docente revocado intenta capturar una nota o asistencia | Permiso rechazado; los registros anteriores permanecen iguales. |
| CA-DIC-03 | Coordinación del país releva con motivo a un docente por otro habilitado | Conserva asistencia, notas y autoría; el nuevo docente continúa y el anterior no modifica. |
| CA-DIC-04 | Coordinación de otro país o grupo cerrado | Relevo rechazado sin cambios. |
| CA-DIC-05 | Estudiante A elegible y B no elegible del mismo grupo | PDF vigente para A y rechazo explícito por asistencia para B. |
| CA-DIC-06 | Reinicio de Streamlit y nueva consulta | Mismos identificadores y datos confirmados en PostgreSQL; versión visible y sin credenciales en documentos públicos. |

La matriz de pruebas de aceptación del PDF final vincula estos criterios con las ejecuciones. No se presenta una ejecución de laboratorio como una demostración simultánea en la página publicada.


## Confirmación posterior para presentar · FUE-013

El 9/12 a las 23:23:04 Verónica confirmó que la aplicación abre la pantalla de acceso y que la etiqueta corresponde a `d36d62d`; autorizó presentar esa versión el 10/12 y mantuvo CP-007 cerrado. **No confirmó recibir el archivo privado ni iniciar sesión con las cuentas**: las diez quedan verificadas por el equipo. Pidió comprobar antes de presentar que el servicio esté activo y tener disponibles las cuentas de los perfiles. [Confirmación y pendientes](Confirmacion_presentacion_2026-12-10.md). Esta actualización no cambia el código aceptado ni acredita un ensayo o nuevas pruebas manuales.
