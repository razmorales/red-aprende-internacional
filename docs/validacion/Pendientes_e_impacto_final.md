# Limitaciones y pendientes de entrega

Registro del 9 de diciembre de 2026 para el código `d36d62dd1da736784e5101549563a8baaaf1729c`. No se identifican fallos en la suite final ejecutada; sí hay limitaciones de verificación, operación y entrega. Las exclusiones acordadas se separan de las funciones pendientes.

| ID y estado | Requisito o proceso afectado | Impacto para la clienta | Acción y responsable |
|---|---|---|---|
| P-01 · CERRADO, FUE-012 | RN-DIC-06; aceptación final y CP-007 | Verónica aceptó la versión d36d62d y consideró suficiente la comprobación de los tres casos negativos. Ya no impide el cierre del piloto. | Respuesta del 9/12, 13:03:52. Registrar su evidencia en SRS, minuta y expediente; conservar los límites acordados. |
| P-02 · Enviado; recepción por confirmar | Acceso de usuarios; RN-DIC-06 | Las diez cuentas fueron comprobadas y enviadas por mensaje directo el 9/12 a las 15:03. En FUE-013 (9/12, 23:23:04) la clienta mantiene expresamente pendiente confirmar la recepción y el inicio de sesión; reconoce las diez cuentas como verificadas por el equipo. | Comprobar que la aplicación esté activa antes de presentar y disponer de las cuentas privadas de los perfiles; conservar el acuse cuando llegue. Las contraseñas no se incluyen en el PDF público, las diapositivas ni GitHub. |
| P-03 · Verificación manual parcial | T1–T4; correspondencia entre demo y versión | Las capturas del 5/12 prueban el recorrido anterior; no bastan por sí solas para afirmar una nueva ejecución integral del código publicado el 9/12. | Raziel identifica las capturas históricas y las consultas actuales; dispone de regresión del mismo árbol. Una repetición manual completa queda sin acreditar. |
| P-04 · Evidencia aislada identificada | RN-DIC-02/03, RN-028-05 y último cupo | No son pruebas manuales en el despliegue. Verónica aceptó expresamente la evidencia aislada de revocación y relevo en FUE-012; no es un bloqueo de aceptación. | Conservar entradas y salidas, entorno e identificadores. No alterar el grupo público cerrado para aparentar una ejecución nueva. |
| P-05 · Límite de servicio aceptado | RN-DIC-04; acceso web y recuperación | Puede haber espera, suspensión por inactividad o indisponibilidad del proveedor. No se garantiza servicio continuo. | Manual de reactivación; comprobar el estado antes de repetir una operación. PostgreSQL conserva registros confirmados; presentar el PDF sin depender de internet. |
| P-06 · No medido de extremo a extremo | Q1; rendimiento HTTP y experiencia de uso | Las cifras de funciones/base de datos no permiten prometer la misma rapidez en la página pública. | Mantener resultados de laboratorio separados; medir HTTP con condiciones reproducibles antes de ofrecer un compromiso de respuesta web. |
| P-07 · Cobertura de prototipo limitada | Prototipo T1–T4 y evidencia de navegación | Hay informe de recorridos y acceso, pero no evidencia de clic individual de las 102 conexiones ni auditoría independiente del evaluador. | Conservar informe y enlace; señalar la cobertura real. El formulario nuevo de relevo se acredita en la aplicación, no en el Figma histórico. |
| P-08 · Ensayo pendiente de Raziel | Demostración y entrega | Sin ensayo cronometrado puede cortarse la exposición antes del resultado final. | Ensayar con el PDF local y cronómetro; objetivo 9:30 con 30 segundos de margen. Registrar el tiempo real, sin inventar que ya se realizó. |
| P-09 · Sin valoración numérica | Q5; satisfacción y conformidad | Existe aceptación final cualitativa del piloto, pero no sustenta un porcentaje o una nota de satisfacción. | Registrar FUE-012 sin inventar puntuación ni pedir otra confirmación de la aceptación obtenida. |

## Exclusiones acordadas, no defectos ocultos

| Límite del alcance | Impacto y alternativa del piloto |
|---|---|
| Cobros, devoluciones y conversión de divisas reales | Los importes son simulados y permanecen en la moneda original; no se procesa dinero ni conciliación bancaria. |
| Videollamada propia | El sistema ofrece el enlace externo; la disponibilidad de la sesión depende de ese servicio. |
| Lista de espera automática | Al llenarse un grupo se informa el estado y se consultan alternativas; no se asignan lugares liberados automáticamente. |
| Diseñador de exámenes y certificación oficial | Se registra la evaluación acordada; los datos ficticios y constancias del piloto no constituyen una certificación educativa real. |

La aprobación del diseño de constancia y del alojamiento quedó resuelta el 8/12. No se conserva como pendiente vigente; sus menciones anteriores pertenecen a los antecedentes históricos.

La aceptación final y el cierre de CP-007 quedaron resueltos en [FUE-012](https://502-b-3-k3h8956.slack.com/archives/C0C0WDPV58T/p1796843032090519). Se conservan las limitaciones de pruebas y operación y las acciones de entrega que todavía no se han confirmado, sin convertirlas en una negativa de aceptación de la clienta.


FUE-013 confirmó la pantalla de acceso y la etiqueta y autorizó presentar el piloto el 10/12; no confirma acceso autenticado de la clienta ni nuevas pruebas del equipo. [Confirmación posterior](Confirmacion_presentacion_2026-12-10.md).
