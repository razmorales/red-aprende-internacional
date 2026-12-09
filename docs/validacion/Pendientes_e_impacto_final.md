# Limitaciones y pendientes de entrega

Registro del 9 de diciembre de 2026 para el código `d36d62dd1da736784e5101549563a8baaaf1729c`. No se identifican fallos en la suite final ejecutada; sí hay limitaciones de verificación, operación y entrega. Las exclusiones acordadas se separan de las funciones pendientes.

| ID y estado | Requisito o proceso afectado | Impacto para la clienta | Acción y responsable |
|---|---|---|---|
| P-01 · Abierto, externo | RN-DIC-06; aceptación final y CP-007 | La clienta aún no ha confirmado que las evidencias del corte permiten cerrar el piloto y la observación. | Raziel comparte el expediente y comprobación; Verónica confirma o solicita ajustes. No cerrar por decisión interna. |
| P-02 · Entrega por confirmar | Acceso de usuarios; RN-DIC-06 | Sin recibir las cuentas por un canal privado, la clienta puede abrir la página, pero no recorrer funciones autenticadas. | Raziel entrega las cuentas de prueba por canal privado y confirma recepción. Nunca incluirlas en PDF, diapositivas ni GitHub. |
| P-03 · Verificación manual parcial | T1–T4; correspondencia entre demo y versión | Las capturas del 5/12 prueban el recorrido anterior; no bastan por sí solas para afirmar una nueva ejecución integral del código publicado el 9/12. | Raziel identifica las capturas históricas y las consultas actuales; dispone de regresión del mismo árbol. Una repetición manual completa queda sin acreditar. |
| P-04 · Laboratorio, sin repetición manual pública | RN-DIC-02/03, RN-028-05 y último cupo | El relevo, correcciones y concurrencia están probados en bases aisladas, pero la clienta no ha observado esos casos manualmente en el despliegue. | Presentar entrada, esperado y observado del laboratorio; si solicita revisión pública, preparar otro grupo ficticio sin modificar el grupo cerrado del recorrido. |
| P-05 · Límite de servicio aceptado | RN-DIC-04; acceso web y recuperación | Puede haber espera, suspensión por inactividad o indisponibilidad del proveedor. No se garantiza servicio continuo. | Manual de reactivación; comprobar el estado antes de repetir una operación. PostgreSQL conserva registros confirmados; presentar el PDF sin depender de internet. |
| P-06 · No medido de extremo a extremo | Q1; rendimiento HTTP y experiencia de uso | Las cifras de funciones/base de datos no permiten prometer la misma rapidez en la página pública. | Mantener resultados de laboratorio separados; medir HTTP con condiciones reproducibles antes de ofrecer un compromiso de respuesta web. |
| P-07 · Cobertura de prototipo limitada | Prototipo T1–T4 y evidencia de navegación | Hay informe de recorridos y acceso, pero no evidencia de clic individual de las 102 conexiones ni auditoría independiente del evaluador. | Conservar informe y enlace; señalar la cobertura real. El formulario nuevo de relevo se acredita en la aplicación, no en el Figma histórico. |
| P-08 · Ensayo pendiente de Raziel | Demostración y entrega | Sin ensayo cronometrado puede cortarse la exposición antes del resultado final. | Ensayar con el PDF local y cronómetro; objetivo 9:30 con 30 segundos de margen. Registrar el tiempo real, sin inventar que ya se realizó. |
| P-09 · Sin valoración numérica | Q5; satisfacción y conformidad | Las aceptaciones cualitativas no sustentan un porcentaje de satisfacción ni una aceptación final. | Registrar la respuesta real; pedir confirmación final, sin atribuir una nota que la clienta no dio. |

## Exclusiones acordadas, no defectos ocultos

| Límite del alcance | Impacto y alternativa del piloto |
|---|---|
| Cobros, devoluciones y conversión de divisas reales | Los importes son simulados y permanecen en la moneda original; no se procesa dinero ni conciliación bancaria. |
| Videollamada propia | El sistema ofrece el enlace externo; la disponibilidad de la sesión depende de ese servicio. |
| Lista de espera automática | Al llenarse un grupo se informa el estado y se consultan alternativas; no se asignan lugares liberados automáticamente. |
| Diseñador de exámenes y certificación oficial | Se registra la evaluación acordada; los datos ficticios y constancias del piloto no constituyen una certificación educativa real. |

La aprobación del diseño de constancia y del alojamiento quedó resuelta el 8/12. No se conserva como pendiente vigente; sus menciones anteriores pertenecen a los antecedentes históricos.
