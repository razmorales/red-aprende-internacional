# Guion de Raziel · demostración final

Actualización del 10 de diciembre de 2026. Código presentado: `d36d62d`, etiqueta `entrega-final-2026-12-09`. Diez diapositivas; tiempo objetivo **9:30**, con treinta segundos de margen. El ensayo real está pendiente de Raziel: la pauta no sustituye una medición con cronómetro. Explicar y señalar la evidencia, sin leer todos los recuadros.

## Cómo usar este guion

Los párrafos de las diapositivas 1 a 10 son el **texto para decir en voz alta**. Las indicaciones de «Señalar», las reglas de repaso y las respuestas para preguntas son instrucciones de preparación: **no se leen completas durante la exposición**.

La idea que une las cuatro tareas es: **la misma persona se inscribe, consulta sus sesiones, obtiene sus resultados y recibe una decisión sobre su constancia**. Explica siempre quién actúa, qué hace y qué resultado se comprueba.

| Tarea | Diapositivas | Resultado que debes dejar claro |
|---|---|---|
| T1 · Inscripción y pago simulado | 3 | Reserva que pasa a inscripción confirmada mediante pago simulado válido. |
| T2 · Sesiones y horarios internacionales | 4 y 5 | Misma sesión en tres zonas y cancelación sin penalizar asistencia. |
| T3 · Registro y cierre académico | 6 | Datos completos, capturados por el docente autorizado y cierre por Coordinación. |
| T4 · Emisión y consulta de constancias | 7 y 8 | Emisión para A, rechazo para B y consulta/descarga de la constancia vigente. |

La diapositiva 9 complementa las tareas con pruebas de excepciones; **no representa una quinta tarea**. La configuración del curso y grupo de la diapositiva 2 es una precondición.

## Tiempos

| Diapositiva | Intervalo | Propósito |
|---|---|---|
| 1 | 0:00–0:30 | Presentar el proyecto y su objetivo. |
| 2 | 0:30–1:10 | Presentar al equipo y las precondiciones. |
| 3 | 1:10–2:40 | T1: identificación, reserva, pago y consulta. |
| 4 | 2:40–3:25 | T2: el mismo instante en tres países. |
| 5 | 3:25–4:25 | T2: celebración, cancelación y asistencia. |
| 6 | 4:25–5:45 | T3: registro académico y cierre autorizado. |
| 7 | 5:45–7:10 | T4: emisión y rechazo explicados. |
| 8 | 7:10–7:55 | T4: consulta, descarga y permanencia. |
| 9 | 7:55–8:55 | Excepciones y comprobaciones adicionales. |
| 10 | 8:55–9:30 | Entrega y estado real de revisión. |

## 1 · Red Aprende Internacional

Buenas tardes. Soy Raziel Morales Pérez, líder del equipo III del grupo 502-B. Nuestro proyecto es Red Aprende Internacional, una aplicación web para gestionar capacitación en Ciudad de México, Bogotá y Madrid.

La idea es que podamos seguir a una misma persona desde su inscripción hasta la decisión sobre su constancia. Vamos a mostrar cuatro tareas completas con capturas de una ejecución real y datos ficticios, para que la demostración no dependa de la conexión a internet.

**Señalar:** nombre del proyecto y pantalla de acceso.

## 2 · Equipo y preparación

El equipo está integrado por Fabián Santiago Jiménez, José Ángel Gaytán Pérez, Luis Antonio Arteaga Lázaro y por mí. Para esta demostración ya dejamos preparado un curso publicado, un grupo de México y las cuentas de cada perfil.

La configuración es una precondición, no una quinta tarea. El curso requiere al menos 80 por ciento de asistencia y 70 de calificación. Utilizamos dos estudiantes del mismo grupo para comparar los resultados. Todo pago es simulado. Las capturas del recorrido inicial son del 5 de diciembre; el 9 verificamos la versión publicada, la consulta de ambos estudiantes y la descarga. Las pruebas nuevas del código presentado se ejecutaron en laboratorio. No afirmamos una repetición manual integral que no hicimos.

**Señalar:** nombres completos y recuadro de precondiciones. No escribir contraseñas ni iniciar un registro en vivo.

## 3 · T1: inscripción y pago

Comenzamos con el estudiante A. Primero se identifica con su cuenta. El sistema determina su perfil y permite consultar los grupos disponibles, el precio y la moneda de cada sede.

Al solicitar la inscripción se reserva un lugar durante treinta minutos. La reserva ocupa cupo mientras está vigente; no equivale todavía a una inscripción confirmada. El pago simulado debe aprobarse antes del vencimiento para confirmar esa misma inscripción.

Aquí vemos el resultado de la operación: quedó confirmada y el pago se registró por 350 pesos mexicanos. Se conserva también el identificador del intento. Esto permite volver a consultar la operación y comprobar que el importe y la moneda no cambiaron. No hay conversión de divisas ni cobros reales.

**Qué señalar, en este orden:**

1. La inscripción del estudiante A y su estado **«Confirmada»**.
2. El importe **«350.00 MXN»**: señalar tanto cantidad como moneda.
3. El estado aprobado del pago simulado y la referencia de la operación, si aparece.

**Reglas que debes recordar, sin leerlas todas:** reserva de treinta minutos; aprobar antes del vencimiento; exactamente al vencer o después no confirma; una persona no ocupa dos lugares; último cupo protegido; rechazo o vencimiento libera lugar; moneda original sin conversión.

**Límite de la captura:** muestra el resultado confirmado, no treinta minutos transcurridos ni dos solicitudes concurrentes. La frontera de tiempo y el último cupo se acreditan con pruebas de laboratorio. No leer UUID completos ni afirmar que la pantalla prueba por sí sola esas excepciones.

**Transición:** «Ya tenemos una inscripción confirmada. Ahora vamos a ver cómo consulta esa persona las sesiones del curso».

## 4 · T2: horarios internacionales

La segunda tarea es la gestión de sesiones. No registramos una sesión distinta por país: cada participante consulta el mismo instante en su zona horaria.

En esta prueba, la sesión del 5 de diciembre corresponde a las 2:50 en Ciudad de México, a las 3:50 en Bogotá y a las 9:50 en Madrid. Las capturas muestran la hora de la sede y su equivalencia para el usuario. Usamos zonas horarias con nombre para considerar sus reglas, no una diferencia fija aplicada a todos los días del año.

**Qué señalar, en este orden:** la fecha de la sesión; **2:50 en Ciudad de México**, **3:50 en Bogotá** y **9:50 en Madrid**; después, los nombres de las zonas horarias. Son las equivalencias de este caso del 5 de diciembre, no una diferencia fija para todo el año.

**Regla importante:** es **una misma sesión y un mismo instante**, presentado según ubicación. La fecha también puede cambiar al convertir la zona. Las capturas se tomaron cuando la sesión todavía estaba programada.

**Transición:** «Además de mostrar el horario correcto, debemos manejar qué ocurre si la sesión se celebra o se cancela».

## 5 · T2: celebración y cancelación

Administración registra la fecha, la zona horaria y el enlace de acceso. Para la prueba se preparó una sesión que después se celebró y otra que se canceló.

También comprobamos una excepción: al intentar declarar celebrada una sesión que aún era futura, el sistema lo rechazó. Después de que llegó la hora, se pudo registrar su celebración.

La sesión cancelada conserva su estado, pero no genera una falta ni aumenta el número de sesiones aplicables. Por eso, en la siguiente parte veremos una sola sesión en el cálculo de asistencia. La misma persona no pierde asistencia por una cancelación de la organización.

**Qué señalar:** primero la sesión **CELEBRADA** y después la **CANCELADA**. Explica el efecto de cada estado; no te quedes solo en leer la etiqueta.

**Reglas importantes:** no declarar celebrada una sesión futura; operar en la sede autorizada; cancelada no genera falta ni entra en el denominador; conservar trazabilidad al reprogramar. La captura del rechazo de sesión futura está en el documento de pruebas, no en esta diapositiva: no apuntar a una evidencia que no se ve.

**Resultado que debes expresar:** «Para el cálculo queda una sesión celebrada aplicable; la cancelada no perjudica al estudiante».

**Transición:** «Con las sesiones resueltas, pasamos a registrar asistencia y evaluación y a cerrar el grupo».

## 6 · T3: registro y cierre académico

La tercera tarea separa las responsabilidades. Administración declara celebrada la sesión de su sede. El docente asignado y habilitado captura asistencia y evaluación. Una revocación bloquea nuevas capturas; Coordinación puede asignar un sustituto habilitado sin borrar la autoría anterior. Este cambio se comprobó en laboratorio y en la interfaz automatizada, sin alterar el grupo público cerrado.

La captura corresponde al momento previo al cierre: A ya tiene una asistencia de una sesión sobre una y una calificación de 70. Todavía aparece la advertencia de que el grupo no está cerrado. Eso distingue tener datos capturados de tener el proceso académico concluido.

Se completaron también los registros de B y Coordinación cerró el grupo con los datos completos. La decisión de constancia se consulta después del cierre. Un responsable local no obtiene acceso general a las otras sedes.

**Qué señalar, en este orden:**

1. Los perfiles **Administración, Docente y Coordinación**, explicando su responsabilidad sin atribuirles facultades de otros.
2. Los datos de A: **una asistencia de una sesión aplicable** y **70 de calificación**.
3. La advertencia de que el grupo **todavía no está cerrado** en esa captura.

**Reglas importantes:** solo el docente asignado y habilitado captura; Coordinación del país cierra cuando sesiones y registros están completos; no se cierra para ocultar datos faltantes. La revocación bloquea nuevas capturas y el relevo conserva registros y autoría. Las correcciones tras el cierre requieren motivo y autorización independiente.

**Límite de la evidencia:** esta captura representa el estado previo al cierre. No decir «aquí ya está cerrado». El resultado posterior se observa al emitir la constancia en la siguiente diapositiva. La revocación y el relevo tienen evidencia de laboratorio y de interfaz automatizada, no una nueva ejecución manual en este grupo público.

**Transición:** «Una vez que Coordinación cierra con los datos completos, podemos decidir quién cumple para recibir constancia».

## 7 · T4: emitir o rechazar

La cuarta tarea es decidir la constancia con los datos del mismo grupo. A asistió a la única sesión celebrada aplicable, por lo que tiene 100 por ciento de asistencia. Su calificación es 70. Cumple ambas condiciones y, con el grupo cerrado, se emitió la constancia que aparece a la izquierda.

B tiene la misma calificación, pero no asistió: su porcentaje es cero. El sistema rechaza su constancia por asistencia insuficiente. Aprobar la evaluación por sí solo no es suficiente.

La cancelación anterior no se contó como ausencia de ninguno de los dos. El diseño gráfico fue aceptado por Verónica el 8 de diciembre. La aceptación del diseño se distingue de la aceptación final del piloto.

**Qué señalar, en este orden:**

1. A: **100 % de asistencia y 70/100**; después la constancia emitida.
2. B: **0 % de asistencia y 70/100**; después el motivo de rechazo por asistencia.
3. Contrastar: ambos tienen nota aprobatoria, pero **solo A cumple las dos condiciones**.

**Reglas importantes:** grupo cerrado; mínimo **80 % y 70/100**, simultáneamente; no redondear al alza una asistencia insuficiente; no contar canceladas; no emitir duplicados.

**Resultado que debes expresar:** «La decisión depende de los datos y de las reglas, no de emitir un documento a cualquier participante».

**Cuidado:** estos son los datos del grupo público. En el laboratorio de relevo A tiene 80 de nota; no mezclar ambas ejecuciones. Tampoco confundir la nota ficticia del curso con nuestra calificación del proyecto.

**Transición:** «La tarea no termina en emitir: el participante debe poder volver a consultar y descargar su documento».

## 8 · T4: volver a consultar

El proceso no termina al mostrar un mensaje de emisión. El estudiante vuelve a consultar y puede descargar el PDF de su constancia vigente.

El 5 de diciembre reiniciamos la aplicación y comprobamos que seguían el mismo folio, la inscripción y el pago de 350 MXN. La consulta del 9 de diciembre que mostramos conserva los resultados de A y el folio emitido anteriormente. Los registros están almacenados en PostgreSQL, fuera del proceso de Streamlit. No presentamos esta consulta como un nuevo reinicio completo.

No corregimos registros mediante SQL para conseguir estos resultados. La preparación de cuentas, curso y grupo se realizó antes y quedó documentada.

**Qué señalar:** tarjeta de constancia vigente, folio y opción de descarga que aparecen en la captura; después la evidencia fechada del pago confirmado. Si el botón no es visible en una vista concreta, explica la función sin señalar una zona inexistente.

**Reglas importantes:** el titular consulta lo propio; descargar vuelve a comprobar vigencia y autorización; una corrección puede invalidar una constancia anterior. El PDF incluye folio, participante, curso, grupo y fecha.

**Límite de la evidencia:** reinicio y persistencia documentados el **5 de diciembre**; consulta y descarga actualizadas el **9**. No afirmar un segundo reinicio completo el 9 ni una nueva inscripción. Persistencia no equivale a disponibilidad continua.

**Transición:** «Además del recorrido principal, comprobamos las excepciones que podrían comprometer cupos y permisos».

## 9 · Excepciones comprobadas

Además del recorrido de las capturas, ejecutamos pruebas automatizadas. Para el último cupo se enviaron dos solicitudes concurrentes: solo una consiguió reservarlo y no hubo sobrecupo. También verificamos operaciones autorizadas en la sede propia y el rechazo al intentar operar sobre una sede ajena.

Estas comprobaciones se ejecutaron en un laboratorio aislado. No afirmamos que dos capturas representen concurrencia real en la página pública. En PostgreSQL aprobaron las 148 pruebas de regresión, ocho escenarios de reserva y pago y siete comprobaciones de cierre. No sumamos esas categorías. Las evidencias incluyen entradas, esperado y obtenido.

La captura izquierda muestra otro resultado real: la constancia rechazada para B. Los totales de pruebas de SQLite y PostgreSQL corresponden a ejecuciones distintas y no se suman.

## 10 · Entrega y revisión

Entregamos el recorrido de las cuatro tareas, la aplicación web del piloto y el repositorio con el código, los documentos y las pruebas organizados por etapas. Se mantienen los pagos simulados y los datos ficticios del alcance.

La versión de código es d36d62d y está fijada con una etiqueta en GitHub. Verónica aceptó este piloto el 9 de diciembre y cerró CP-007. También aceptó la evidencia aislada del relevo docente. Se mantienen los pagos simulados y las limitaciones del alojamiento: puede suspenderse y no ofrecemos un compromiso de respuesta HTTP. Estas condiciones y su impacto están explicados en el documento.

Con esto termina la demostración. Quedo atento a sus preguntas.

## Repaso de las cuatro tareas · solo para estudiar y responder preguntas

### T1 · Qué debes poder explicar sin mirar el guion

- **Actor:** estudiante activo con perfil válido.
- **Entrada:** grupo abierto, disponibilidad, precio y moneda.
- **Proceso:** identificarse → consultar → reservar → simular pago → consultar estado.
- **Salida:** confirmación si el pago se aprueba dentro del plazo; de lo contrario, estado y motivo sin sobrecupo.
- **Excepción clave:** dos solicitudes al último lugar; solo una reserva válida y recuentos consistentes. Se probó en laboratorio.
- **Si preguntan por pagos reales:** no hay cobros, devoluciones ni conversión bancaria; es una simulación acordada.

### T2 · Qué debes poder explicar sin mirar el guion

- **Actores:** Administración de Sede gestiona y los participantes consultan.
- **Entrada:** grupo, fecha, hora, zona y enlace externo.
- **Proceso:** programar → mostrar equivalencias → celebrar/cancelar/reprogramar → aplicar el estado a los registros académicos.
- **Salida:** horario comprensible y estado trazable con efecto correcto en asistencia.
- **Excepción clave:** cancelación institucional no genera ausencia ni aumenta el denominador.
- **Si preguntan por horario de verano:** se usa zona y fecha, no una suma fija de horas.

### T3 · Qué debes poder explicar sin mirar el guion

- **Actores:** Administración resuelve sesiones; docente asignado y habilitado captura; Coordinación del país cierra.
- **Entrada:** inscripciones confirmadas, sesiones aplicables y datos académicos.
- **Proceso:** registrar asistencia y nota → verificar integridad → cerrar con autorización.
- **Salida:** grupo cerrado con datos completos y decisiones auditables.
- **Excepciones clave:** faltan registros, docente revocado, coordinador ajeno o corrección posterior sin autorización: se rechaza la operación correspondiente.
- **Si preguntan por inscripción tardía:** cuentan las sesiones celebradas aplicables desde la confirmación; sin sesiones aplicables no se inventa un porcentaje ni elegibilidad.
- **Si preguntan por relevo:** sustituto habilitado, motivo y grupo sin cierre; se conserva autoría anterior. Evidencia aislada identificada y aceptada por Verónica.

### T4 · Qué debes poder explicar sin mirar el guion

- **Actores:** Administración emite; estudiante titular consulta y descarga.
- **Entrada:** grupo cerrado, asistencia y evaluación del participante.
- **Proceso:** comprobar ambas condiciones → emitir o rechazar con motivo → consultar/descargar vigente.
- **Salida:** A obtiene PDF; B recibe rechazo por asistencia en el mismo grupo.
- **Excepciones clave:** no emitir si falta una condición; no duplicar; no ofrecer como vigente una constancia invalidada.
- **Si preguntan por la fórmula:** presencias / sesiones celebradas aplicables × 100; canceladas excluidas; cero sesiones aplicables no significa aprobación automática.

## Limitaciones que debes dejar claras

No leer esta lista entera en la exposición: menciona el límite al mostrar su evidencia y resume el alojamiento al cerrar. Para preguntas, conserva estos puntos:

- El piloto **sí fue aceptado** y CP-007 quedó cerrado. No presentar la aceptación como pendiente.
- Capturas del recorrido inicial del 5/12 y consultas del 9/12; no se acredita una nueva ejecución manual integral del corte final.
- Concurrencia, revocación y relevo tienen evidencia aislada; no decir que se ejecutaron manualmente en el grupo público.
- El alojamiento gratuito puede suspenderse y no hay P95 HTTP medido ni garantía de servicio continuo.
- Las cuentas se enviaron por privado; su recepción no está confirmada en el corte documental. No mostrar contraseñas.
- Si aún no realizaste el ensayo o la entrega académica, no darlos por completados.

## Para ensayar sin internet

Descargar `502_B_3_Diapositivas.pdf` antes de salir. Abrirlo en un lector de PDF a pantalla completa; usar las flechas del teclado o los marcadores para cambiar de página. Los bordes laterales enlazan a la página anterior y siguiente. El enlace a GitHub es complementario y necesita internet; las capturas se muestran sin conexión.

Ensayar al menos una vez con cronómetro. Si se acerca el minuto nueve, cerrar la explicación de excepciones y pasar al cierre. No añadir teoría, instalación, contraseñas ni recorridos nuevos. Tener a mano la documentación de aceptación para las preguntas.

## Registro del ensayo real

| Ensayo | Fecha y duración medida | Ajuste necesario |
|---|---|---|
| 1 | Pendiente de realizar por Raziel | Completar después de exponer en voz alta con las diez diapositivas. |
| 2, si supera 9:30 | Pendiente, solo si se necesita | Recortar repeticiones; conservar inicio, regla y resultado de T1–T4. |

En el ensayo comprobar: abrir el PDF sin internet; cambiar páginas con el teclado; leer importes y motivos desde la distancia prevista; llegar al cierre antes de 9:30; disponer de una segunda copia local o USB. El enlace externo a GitHub requiere conexión, pero el contenido de la demostración no.

Los párrafos hablados se mantienen separados de las notas de preparación. No sumar las listas de reglas y repaso al discurso: harían exceder el tiempo. La tabla de tiempos es una pauta, no un ensayo medido. Confirmar el margen real con cronómetro.
