# Red Aprende Internacional

Sistema de gestión de capacitación para una red con sedes piloto en Ciudad de México, Bogotá y Madrid. Proyecto de Ingeniería de Software de la Universidad Tecnológica de la Mixteca, grupo 502-B, equipo III.

## Estado del proyecto

Se completó la etapa de descubrimiento y acuerdo del segundo parcial. El alcance fue aceptado por la clienta con las precisiones incorporadas en el acta 1.1. En develop están integrados cursos, grupos, reservas, pagos simulados, interfaces Streamlit y sesiones con horarios internacionales. También se integraron el acceso por cuenta y el recorrido académico de Arteaga, con 96 pruebas actuales aprobadas. El detalle de esta revisión y sus pendientes está en el informe de integración de Arteaga.

## Documentación

- [Entrega del segundo parcial](docs/502_B_3.pdf). Incluye entrevistas, SRS inicial, prototipo, metodología, métricas, plan de desarrollo y acta con evidencia de aceptación.
- [Prototipo visual completo](docs/Prototipo_Red_Aprende_Internacional.pdf). Contiene las 31 diapositivas de la versión 0.3, con el recorrido, las pantallas y los casos excepcionales del piloto.
- [Acta de alcance 1.1](docs/alcance/Acta_de_alcance_v1.1.pdf).
- [Fuente LaTeX del acta](docs/alcance/Acta_de_alcance_v1.1.tex).

El PDF entregado el 3 de noviembre de 2026 se conserva como referencia de esa entrega. Las decisiones posteriores deberán registrarse con su fecha y evidencia.

## Alcance del piloto

- Cursos y grupos organizados por país y sede, con asignación de docentes.
- Horarios de sede y equivalencias para cada usuario.
- Inscripciones, cupos y reservas de 30 minutos durante el pago simulado.
- Registro de asistencia y calificación final.
- Constancias sujetas a aprobación académica, con folio único e historial.
- Permisos para Dirección Internacional, Coordinación de País, Administración de Sede, Docente y Estudiante.

El piloto utiliza enlaces externos de videoconferencia y pagos simulados. Quedan fuera la lista de espera, los cobros y devoluciones bancarias reales, la conversión de divisas, una plataforma propia de videollamadas y el diseño de exámenes.

## Reglas principales

- El curso piloto requiere al menos 80 % de asistencia y 70/100 de calificación final. Ambas condiciones deben cumplirse.
- Una sesión cancelada por la institución no genera ausencia. Si se reprograma, solo se cuenta la celebrada. Sin sesiones celebradas, la asistencia es no calculable y se bloquea la constancia.
- Las reservas vigentes y las inscripciones confirmadas ocupan cupo. Las solicitudes simultáneas no pueden reservar el mismo último lugar.
- Un pago rechazado o una reserva vencida libera el cupo. Una aprobación tardía se registra sin confirmar la inscripción.
- Cada grupo tiene un precio ficticio fijo en MXN, COP o EUR según la sede organizadora. Cada intento conserva el importe y la moneda originales.

Los detalles y criterios de aceptación se encuentran en el acta y el SRS.

## Método y métricas

Se eligió el modelo en espiral de Boehm. Los ciclos consideran objetivos, análisis y reducción de riesgos, desarrollo y validación, y planificación del siguiente ciclo.

Las cinco métricas seleccionadas son tiempo de respuesta, tiempo de corrección de fallos de seguridad, defectos abiertos por gravedad, porcentaje de pruebas de aceptación aprobadas y satisfacción de la clienta. Las metas del equipo y sus condiciones de medición están documentadas en la entrega.

## Equipo

- Raziel Morales Pérez — liderazgo, entrevista, evidencias y alcance.
- Fabián Santiago Jiménez — coordinación del SRS, cursos, grupos, inscripciones, cupos y datos.
- José Ángel Gaytán Pérez — prototipo, recorrido e interfaces.
- Luis Antonio Arteaga Lázaro — metodología, métricas, plan, permisos y aprobación.

## Desarrollo

La aplicación de demostración usa Python, SQLite y Streamlit. Se ejecuta localmente con cuentas ficticias autenticadas. Consulta [las instrucciones de interfaces](docs/LEEME_GAYTAN.md) y [la integración de Gaytán](docs/Integracion_Gaytan_2026-11-28.md). El recorrido académico cuenta con pruebas automatizadas integradas; la revisión visual y la revisión con la clienta siguen pendientes.

## Uso de IA

Se utilizó ChatGPT (OpenAI) como apoyo para preparar entrevistas, redactar y revisar documentación y organizar esta publicación. La declaración de uso de IA de la entrega académica está incluida en su PDF. El equipo es responsable de revisar las futuras contribuciones antes de integrarlas.

La copia pública del PDF omite la imagen de la firma manuscrita del líder. La entrega académica original conserva su firma.

## Integración del 28 de noviembre

Cursos, grupos, inscripciones y pagos están conectados en la rama de desarrollo. [Estado y pruebas de integración](docs/Integracion_2026-11-28.md).

### Revisión con la clienta

- [Informe del avance del 28 de noviembre](docs/Avance_revision_cliente_2026-11-28.pdf). Estado real, resultados esperados y observados, instrucciones y límites.
- [Aclaraciones incorporadas al SRS](docs/Actualizacion_SRS_2026-11-28.md). Cinco reglas confirmadas por Verónica el 27 de noviembre.

### Interfaces y sesiones integradas

[Resultados de integración de Gaytán](docs/Integracion_Gaytan_2026-11-28.md): 67 pruebas actuales aprobadas, incluida una prueba de pantallas del recorrido parcial, y 12 pruebas históricas ejecutadas por separado.

## Acceso y módulo académico de Arteaga

Consulta [las instrucciones de ejecución y demostración](docs/LEEME_ARTEAGA.md), [los requisitos y su trazabilidad](docs/SRS_ARTEAGA.md), [las actividades y pendientes](docs/ACTIVIDADES_ARTEAGA.md) y [el registro de pruebas](docs/evidencias/pruebas_arteaga.txt).

```bash
python -m pip install -r requirements.txt
python -m examples.setup_arteaga
python -m streamlit run interfaz.py
python -m unittest discover -s tests -v
```

El aprovisionamiento solicita una contraseña local para las cuentas nuevas. El seguimiento de las cinco métricas se encuentra en [el registro de métricas](docs/metricas_arteaga.csv).

## Informe individual de Luis Antonio

[Informe individual en PDF](output/pdf/Informe_Individual_Luis_Antonio_Red_Aprende.pdf). Incluye la prueba continua del mismo estudiante y sus resultados esperados y obtenidos. El corte de verificación registra 94 pruebas aprobadas.

## Ajuste de demostración a cuatro tareas

[Informe individual actualizado v2](output/pdf/Informe_Individual_Luis_Antonio_Red_Aprende_v2.pdf) y [selección propuesta, cambios y comprobaciones de calidad](docs/AJUSTE_TAREAS_ARTEAGA.md). La selección requiere acuerdo del equipo. El informe distingue las 94 pruebas verificadas de las mediciones y revisiones pendientes.

## Corte actual de integración

[Integración de Arteaga](docs/Integracion_Arteaga_2026-11-28.md): 96 pruebas actuales aprobadas, incluidas tres de pantallas autenticadas. Los registros anteriores de 39, 40, 67, 93 y 94 corresponden a cortes históricos. Quedan propuestas por validar con la clienta y la revisión visual de Figma y aplicación.
