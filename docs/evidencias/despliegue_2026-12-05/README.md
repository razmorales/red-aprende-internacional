# Recorrido del piloto publicado · 5 de diciembre de 2026

Verificación realizada por Raziel con apoyo de Codex, sobre la rama desplegada `d535095`. El [PR #9](https://github.com/razmorales/red-aprende-internacional/pull/9) se integró después como `90c71a5` en develop y main. La integración conserva el mismo código funcional comprobado.

## Preparación e identidad

Curso **RAI · Piloto Arteaga**, grupo **Piloto MX**, identificador `af3f7044-ebb9-4e58-8000-de5c874729ae`. Curso, grupo abierto, criterios, precio y cuentas ya estaban preparados por el aprovisionamiento del piloto. No se presentan como operaciones creadas durante esta revisión. Se usaron dos participantes ficticios del mismo grupo: estudiante_a (`demo-student-ja`) y estudiante_b (`demo-student-b`). Los identificadores completos se conservan en [recorrido.json](recorrido.json).

## Casos ejecutados por interfaz

| Caso | Entrada y acción | Resultado esperado | Resultado observado y evidencia |
|---|---|---|---|
| WEB-01 · T1, reserva | A solicita inscripción en Piloto MX | Reserva de treinta minutos con intento de pago | Reserva creada; [captura](capturas/02_pago_pendiente.jpg). |
| WEB-02 · T1, pago | Aprobar el pago ficticio de A antes de vencer | Confirmar la inscripción sin cambiar importe o moneda | Confirmada, 350.00 MXN; [captura](capturas/03_pago_confirmado_A.jpg). |
| WEB-03 · T1, segundo participante | B solicita y aprueba su pago en el mismo grupo | Inscripción independiente, mismo precio y moneda | Confirmada, 350.00 MXN y otro intento; [captura](capturas/04_pago_confirmado_B.jpg). |
| WEB-04 · T2, horarios | Sesión del 05/12/2026, 02:50 México; consultar Colombia y España | Mismo instante con equivalencias de zona | 03:50 Colombia y 09:50 Madrid; [Colombia](capturas/05_horario_colombia.jpg), [España](capturas/06_horario_espana.jpg). |
| WEB-05 · T2, estado futuro | Intentar marcar celebrada antes de la hora de inicio | Rechazar sin anticipar la celebración | “Una sesión futura no puede marcarse como celebrada”; [captura](capturas/07_sesion_futura_rechazada.jpg). Se volvió a intentar después del inicio. |
| WEB-06 · T2, cancelación | Cancelar otra sesión del grupo; marcar celebrada la primera después de su inicio | Estados persistentes y cancelada fuera del denominador | Una celebrada y una cancelada; [captura](capturas/08_estados_sesiones.jpg). |
| WEB-07 · T3, registro de B | Docente: ausencia en la celebrada y nota 70 | 0/1, 0 %, 70/100 | Datos registrados por formulario; [captura](capturas/09_academico_B.jpg). |
| WEB-08 · T3, registro de A | Docente: presencia en la celebrada y nota 70 | 1/1, 100 %, 70/100 | Datos registrados por formulario; [captura](capturas/10_academico_A.jpg). La cancelada no añadió una ausencia. |
| WEB-09 · T3, cierre | Coordinación de México cierra el grupo | Cerrar con los registros completos de ambos estudiantes | Cierre efectuado; desaparece la condición “Grupo sin cierre académico”; [captura](capturas/11_cierre_academico.jpg). Se confirma además mediante la emisión posterior. |
| WEB-10 · T4, rechazo | Administración intenta emitir para B | Bloquear por asistencia insuficiente | “Asistencia inferior al mínimo”; [captura](capturas/12_constancia_rechazada_B.jpg). |
| WEB-11 · T4, emisión y descarga | Administración emite para A y descarga | Folio único y PDF de la misma persona, curso y grupo | Folio `2103c5c7-e41b-498b-a7d7-d150bb78a6d7`; [pantalla](capturas/13_constancia_emitida_A.jpg), [PDF descargado](Constancia_demostracion_A.pdf). Se verificaron texto, folio y una página. |
| WEB-12 · Persistencia | Reiniciar desde Manage app y acceder de nuevo como A | Conservar la inscripción, importe, intento y constancia | Mismo folio, 100 %, 70/100 y pago de 350.00 MXN; [constancia](capturas/15_persistencia_constancia.jpg), [pago](capturas/16_persistencia_pago.jpg), [consulta textual](persistencia_constancia.txt). |

## Resultado y límites

Los doce casos anteriores obtuvieron el resultado esperado. No se cuentan como doce pruebas nuevas de la suite automatizada ni se suman a sus 144 casos PostgreSQL. Se modificaron datos ficticios mediante los formularios y perfiles correspondientes; no se editaron tablas a mano ni se relajaron reglas para obtener el resultado. Piloto MX queda cerrado como resultado intencional de este recorrido: para repetir desde cero se prepara otro grupo, sin borrar la evidencia.

La reserva concurrente del último lugar, los límites de vencimiento y los permisos entre sedes se comprobaron en [el laboratorio aislado](../revision_2026-12-05/ci/README.md); no se afirma haberlos repetido manualmente sobre Neon. La comprobación horaria utilizó la selección de zona del usuario desde la sesión consultada; no fueron tres participantes simultáneos conectados desde países distintos.

La aplicación presentó esperas y una reconexión temporal. Se recuperó y permitió completar el recorrido. No se midió un P95 HTTP válido: la meta de rendimiento del laboratorio no se traslada al servicio público. Se mantiene el respaldo sin internet para exponer.

El PDF descargado todavía identifica su diseño como propuesta pendiente de revisión de Verónica. La aceptación del avance de noviembre no es aceptación final de este despliegue. CP-007 permanece abierto en el seguimiento de la clienta, aunque su validación técnica esté cubierta por la suite.
