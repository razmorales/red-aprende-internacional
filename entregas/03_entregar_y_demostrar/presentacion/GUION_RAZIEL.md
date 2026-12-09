# Guion de Raziel · demostración final

Versión del 5 de diciembre de 2026, correspondiente a las diez diapositivas aprobadas. Tiempo previsto: **9:30**, con treinta segundos de margen. Es una pauta para ensayar; el tiempo real todavía debe medirse con cronómetro. Explicar y señalar la evidencia, sin leer todos los recuadros.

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

La configuración es una precondición, no una quinta tarea. El curso requiere al menos 80 por ciento de asistencia y 70 de calificación. Utilizamos dos estudiantes del mismo grupo para comparar los resultados. Todo pago que verán es simulado: no se realiza ningún cobro.

**Señalar:** nombres completos y recuadro de precondiciones. No escribir contraseñas ni iniciar un registro en vivo.

## 3 · T1: inscripción y pago

Comenzamos con el estudiante A. Primero se identifica con su cuenta. El sistema determina su perfil y permite consultar los grupos disponibles, el precio y la moneda de cada sede.

Al solicitar la inscripción se reserva un lugar durante treinta minutos. La reserva ocupa cupo mientras está vigente; no equivale todavía a una inscripción confirmada. El pago simulado debe aprobarse antes del vencimiento para confirmar esa misma inscripción.

Aquí vemos el resultado de la operación: quedó confirmada y el pago se registró por 350 pesos mexicanos. Se conserva también el identificador del intento. Esto permite volver a consultar la operación y comprobar que el importe y la moneda no cambiaron. No hay conversión de divisas ni cobros reales.

**Señalar:** «Confirmada», «350.00 MXN» y estado aprobado. El identificador completo se conserva en la evidencia escrita; no leerlo en voz alta.

## 4 · T2: horarios internacionales

La segunda tarea es la gestión de sesiones. No registramos una sesión distinta por país: cada participante consulta el mismo instante en su zona horaria.

En esta prueba, la sesión del 5 de diciembre corresponde a las 2:50 en Ciudad de México, a las 3:50 en Bogotá y a las 9:50 en Madrid. Las capturas muestran la hora de la sede y su equivalencia para el usuario. Usamos zonas horarias con nombre para considerar sus reglas, no una diferencia fija aplicada a todos los días del año.

**Señalar:** las tres horas y las zonas. Las capturas se tomaron cuando la sesión todavía estaba programada.

## 5 · T2: celebración y cancelación

Administración registra la fecha, la zona horaria y el enlace de acceso. Para la prueba se preparó una sesión que después se celebró y otra que se canceló.

También comprobamos una excepción: al intentar declarar celebrada una sesión que aún era futura, el sistema lo rechazó. Después de que llegó la hora, se pudo registrar su celebración.

La sesión cancelada conserva su estado, pero no genera una falta ni aumenta el número de sesiones aplicables. Por eso, en la siguiente parte veremos una sola sesión en el cálculo de asistencia. La misma persona no pierde asistencia por una cancelación de la organización.

**Señalar:** estados CELEBRADA y CANCELADA. La captura del rechazo de sesión futura se encuentra en la documentación de pruebas, no en esta diapositiva.

## 6 · T3: registro y cierre académico

La tercera tarea separa las responsabilidades. Administración declara celebrada la sesión de su sede. El docente asignado captura la asistencia y la evaluación de sus estudiantes. Coordinación realiza el cierre cuando los registros están completos.

La captura corresponde al momento previo al cierre: A ya tiene una asistencia de una sesión sobre una y una calificación de 70. Todavía aparece la advertencia de que el grupo no está cerrado. Eso distingue tener datos capturados de tener el proceso académico concluido.

Se completaron también los registros de B y se cerró el mismo grupo con el perfil autorizado. La decisión de constancia se consulta después del cierre. Los permisos dependen del perfil y del alcance de la cuenta; un responsable local no obtiene acceso general a las otras sedes.

**Señalar:** Administración, Docente y Coordinación; datos de A y advertencia previa al cierre. No afirmar que una captura del grupo abierto demuestra por sí sola el cierre: el resultado posterior está en las diapositivas siguientes.

## 7 · T4: emitir o rechazar

La cuarta tarea es decidir la constancia con los datos del mismo grupo. A asistió a la única sesión celebrada aplicable, por lo que tiene 100 por ciento de asistencia. Su calificación es 70. Cumple ambas condiciones y, con el grupo cerrado, se emitió la constancia que aparece a la izquierda.

B tiene la misma calificación, pero no asistió: su porcentaje es cero. El sistema rechaza su constancia por asistencia insuficiente. Aprobar la evaluación por sí solo no es suficiente.

La cancelación anterior no se contó como ausencia de ninguno de los dos. El diseño gráfico fue aceptado por Verónica el 8 de diciembre. La aceptación del diseño se distingue de la aceptación final del piloto.

**Señalar:** A 100 y 70; B cero y 70; motivo concreto del rechazo. No confundir estas calificaciones ficticias del curso con la evaluación académica del proyecto.

## 8 · T4: volver a consultar

El proceso no termina al mostrar un mensaje de emisión. El estudiante vuelve a consultar y puede descargar el PDF de su constancia vigente.

Reiniciamos la aplicación y comprobamos que seguían el mismo folio, la inscripción y el pago de 350 MXN. La consulta actual conserva los resultados de A y el folio emitido anteriormente. Los registros están almacenados en PostgreSQL, fuera del proceso de Streamlit.

No corregimos registros mediante SQL para conseguir estos resultados. La preparación de cuentas, curso y grupo se realizó antes y quedó documentada.

**Señalar:** tarjeta de constancia y pago confirmado. Las capturas del 5 de diciembre incluyen el ajuste visual posterior, conservando los identificadores de la misma operación.

## 9 · Excepciones comprobadas

Además del recorrido de las capturas, ejecutamos pruebas automatizadas. Para el último cupo se enviaron dos solicitudes concurrentes: solo una consiguió reservarlo y no hubo sobrecupo. También verificamos operaciones autorizadas en la sede propia y el rechazo al intentar operar sobre una sede ajena.

Estas comprobaciones se ejecutaron en un laboratorio aislado. No afirmamos que dos capturas representen concurrencia real en la página pública. En PostgreSQL aprobaron las 148 pruebas de regresión y los ocho escenarios de revisión. Las evidencias incluyen entradas, resultados esperados y resultados obtenidos.

La captura izquierda muestra otro resultado real: la constancia rechazada para B. Los totales de pruebas de SQLite y PostgreSQL corresponden a ejecuciones distintas y no se suman.

## 10 · Entrega y revisión

Entregamos el recorrido de las cuatro tareas, la aplicación web del piloto y el repositorio con el código, los documentos y las pruebas organizados por etapas. Se mantienen los pagos simulados y los datos ficticios del alcance.

El acta y el avance anterior están aceptados. El diseño de constancia ya fue aceptado. La conformidad final del producto se registrará cuando la clienta la confirme expresamente. No sustituimos esa respuesta con nuestra aprobación interna de las diapositivas.

Con esto termina la demostración. Quedo atento a sus preguntas.

## Para ensayar sin internet

Descargar `502_B_3_Diapositivas.pdf` antes de salir. Abrirlo en un lector de PDF a pantalla completa; usar las flechas del teclado o los marcadores para cambiar de página. Los bordes laterales enlazan a la página anterior y siguiente. El enlace a GitHub es complementario y necesita internet; las capturas se muestran sin conexión.

Ensayar al menos una vez con cronómetro. Si se acerca el minuto nueve, cerrar la explicación de excepciones y pasar al cierre. No añadir teoría, instalación, contraseñas ni recorridos nuevos. Tener a mano la documentación de aceptación para las preguntas.
