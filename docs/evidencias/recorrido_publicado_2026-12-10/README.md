# Recorrido manual publicado · 10 de diciembre de 2026

Ejecución real mediante la interfaz del piloto, con datos ficticios. Código observado en Información del piloto: `d36d62dd1da736784e5101549563a8baaaf1729c`, etiqueta `entrega-final-2026-12-09`. No se modificó el código ni el grupo histórico del 5 de diciembre.

## Preparación e identidad

Curso: **Programa de formación internacional**. Grupo nuevo: **Demostración final · México · 10 dic**. Sede Ciudad de México, dos lugares y precio de **350.00 MXN**. Docente asignado y habilitado. Participantes: **Estudiante A** y **Estudiante B**, cuentas ficticias existentes. Las acciones se hicieron con los perfiles estudiante, Administración de Sede, Docente y Coordinación de País.

## Entradas, ejecución y resultado

| Tarea y requisito | Entrada y procedimiento | Esperado | Obtenido y evidencia |
|---|---|---|---|
| T1 · RF-003, RF-004 y moneda del acta 1.1 | A y B solicitan inscripción por separado y aprueban el pago simulado de 350 MXN dentro del plazo. | Reservas identificadas y posterior confirmación, conservando moneda e importe. | Ambas confirmadas. A: `16c126fa-f5e8-4a3e-a91f-3cba76a95417`; intento `a23edc71-0846-4e3d-9b08-1a46bffb1d0c`. B: `94ca286f-aa73-4b54-85d7-06529921ad63`; intento `8d9f695a-ffda-4a35-b4ef-2798bd04b2c0`. Capturas 01–04 y 20. |
| T2 · Horarios y RN-028-04 | Sesión principal el 10/12 a las 16:10 en México, posterior a las dos confirmaciones. Consultar las zonas Colombia y España. Registrar otra sesión a las 16:20 y cancelarla. | Un mismo instante: México 16:10 CST, Bogotá 17:10 -05 y Madrid 23:10 CET; cancelada fuera del denominador. | Horarios coincidentes; enlace de acceso disponible para A. Sesión principal CELEBRADA y segunda CANCELADA. Capturas 06–10 y 13. El enlace HTTPS usa example.org: no se prueba una videollamada real. |
| T2 · Sesión futura | Intentar marcar la principal como celebrada antes de las 16:10. | Rechazo sin anticipar la celebración. | Mensaje «Una sesión futura no puede marcarse como celebrada». Después del inicio, celebración permitida. Capturas 12 y 13. |
| T3 · Registros y cierre | Docente registra A presente y nota 70; B ausente y nota 70. Coordinación cierra el grupo con los registros completos. | A: 1/1 y 100 %; B: 0/1 y 0 %. Cancelada excluida. Cierre autorizado. | Resultados conservados; desaparece el aviso de cierre pendiente y permanece la asistencia insuficiente de B. Capturas 14–16 y 21. Se verificó el resultado persistido, no solo el texto del formulario. |
| T4 · RF-LA-003 y RN-DIC-05 | Administración intenta emitir para B, después emite para A. A consulta con su cuenta y descarga el PDF. | Rechazo de B por asistencia; A obtiene constancia vigente con los campos acordados. | B rechazado con «Asistencia inferior al mínimo». A: folio `c7d858eb-7f72-4e1f-ad43-e6a7da085f9c`, emitido el 10/12/2026. PDF real descargado. Capturas 17–19 y 22; archivo Constancia_A.pdf. |
| Consulta posterior | A vuelve a Inscripciones después del cierre y de la emisión. | La misma inscripción y pago aprobado de 350 MXN. | Misma referencia 16c126fa, confirmada y pago aprobado. Captura 20. No se realizó otro reinicio del servicio. |

## Alcance comprobado y límites

Se repitieron manualmente las cuatro tareas principales con operaciones nuevas sobre la versión publicada. Esta evidencia sustituye la limitación de no tener una repetición integral del corte final; los antecedentes del 5 y 9 de diciembre conservan sus fechas e identificadores.

Las dos inscripciones fueron secuenciales: no se presentan como prueba de concurrencia. Último cupo, revocación y relevo docente, correcciones e invalidación mantienen evidencia aislada. No se comprobó una videollamada, un cobro real ni un nuevo reinicio, respaldo o recuperación de Neon. La aceptación de Verónica corresponde al código etiquetado y no se inventa una nueva respuesta sobre estas capturas.

Durante la captura se comprobó que seleccionar otro participante requiere esperar la actualización y consultar el dato guardado. La nota de B se volvió a introducir mientras figuraba pendiente y se verificó su persistencia en otro perfil antes del cierre. No se corrigieron registros mediante SQL ni edición manual de la base.

## Archivos

Las imágenes JPG son capturas reales de 1280 × 720. Los TXT conservan la observación de la interfaz disponible en cada paso. Algunos campos largos requieren desplazamiento: las diapositivas utilizan recortes del área relevante, manteniendo la proporción y sin alterar valores ni inventar pantallas. Constancia_A.pdf es el archivo descargado del piloto.
