> **Antecedente de trabajo.** Este documento conserva el corte y las observaciones de su autor. Para el estado vigente, las pruebas más recientes y los pendientes de la entrega final, consultar [Estado actual](validacion/ESTADO_ACTUAL.md). Los conteos de distintas versiones no se suman.

# Integración conjunta de los PR #3, #4 y #5

Revisión del 29 de noviembre de 2026, coordinada por Raziel Morales Pérez.

## Fuentes incorporadas

- Base: develop 5d8dd8f.
- Gaytán, PR #3: 9f5d1e6. Interfaz de grupos y propuesta PDF.
- Arteaga, PR #4: 87a9a59. Incluye el trabajo de Gaytán y el primer commit de Fabián 627df58; conecta directorio, registro compartido y descarga PDF validada.
- Fabián, PR #5: ca9e272. Incorpora además 268d5b2 (cuentas sintéticas del guion), 8574cba (evidencias) y documentación actualizada.

Se incorporaron ambas ramas conservando sus padres e historial. No se reemplazó el registro migrable de Arteaga por el esquema inicial de tres columnas de Fabián. Los cortes 108 y 138 corresponden a versiones diferentes, no se suman.

## Resultado funcional

- La inscripción valida en su transacción que la cuenta exista, esté activa y tenga perfil estudiante. Un actor sintético que afirme ser estudiante no evita la validación persistida.
- La creación de grupos exige cuenta docente activa y habilitación explícita para ese curso. El callback no puede ampliar permisos. La interfaz consulta el registro compartido en SQLite, sin RAI_TEACHER_COURSES.
- Se conservan fechas, revocaciones e historial de las dos variantes anteriores del registro docente. No se inventa un autor para habilitaciones históricas sin autor conocido.
- La pantalla permite crear grupo, fijar precio, abrir inscripciones y reservar con un estudiante activo.
- La descarga de constancia produce PDF desde un registro emitido y vigente. La generación diferida vuelve a comprobar sesión, permisos, folio, invalidación y elegibilidad. No crea un nuevo folio. El diseño sigue propuesto.

## Pruebas y escenarios

La primera repetición de la combinación aprobó las 138 pruebas aportadas. Se detectó un defecto adicional fuera de esa suite: el programa de carga insertaba tres valores posicionales en la tabla docente compartida de seis columnas. Se corrigió usando columnas explícitas y se añadió una prueba de regresión de sus datos iniciales.

Corte final: 139 pruebas aprobadas, sin fallos ni omisiones. Incluye los recorridos de pantallas autenticadas, integridad de estudiantes, habilitación docente, migraciones y descarga PDF.

También se repitieron los ocho escenarios de Verónica y el guion de seis escenarios de Fabián, todos conformes. Son ejecuciones de evidencia separadas; no se suman a las 139 pruebas de la suite. Bases temporales, identidades ficticias, relojes controlados para vencimiento y conexiones/hilos separados para el último cupo.

Evidencias: [suite](evidencias/integracion_pr4_pr5/pruebas_2026-11-29.txt), [ocho casos](evidencias/integracion_pr4_pr5/casos_veronica_2026-11-29.json), [guion de Fabián](evidencias/integracion_pr4_pr5/demo_2026-11-29.json).

## Rendimiento: meta de reserva no alcanzada

Repetición local con 20 hilos, cinco rondas, 100 cursos, 300 grupos y 3,000 inscripciones iniciales, sin activar WAL ni cambiar la durabilidad SQLite:

| Operación | Intentos / éxitos | P95 observado | Meta | Resultado |
|---|---|---|---|---|
| Consulta de cursos | 100 / 100 | 112.463 ms | 1,000 ms | Cumple en módulos locales |
| Reserva | 100 / 100 | 1,137.353 ms | 1,000 ms | No cumple; supera en 137.353 ms |

Resultado de integridad: cero grupos con sobrecupo y datos consistentes. [Datos completos](evidencias/integracion_pr4_pr5/carga_2026-11-29.json).

Las 600 operaciones que reportó Fabián pertenecen a sus tres ejecuciones previas. Sus P95 de reserva fueron 1,238.334, 1,236.763 y 1,034.618 ms (esta última con WAL experimental); tampoco cumplieron la meta. Se conservan como antecedentes y no se mezclan muestras o entornos para fabricar un P95 combinado. La repetición actual no constituye rendimiento web con login y renderizado.

## Pendientes y decisiones propuestas

- Optimizar y repetir la carga de reservas hasta comprobar la meta, sin reducir la concurrencia o relajar las reglas para obtener un resultado favorable.
- Confirmar quién mantiene las habilitaciones; el piloto propone Dirección Internacional. La política sobre grupos existentes después de revocar una habilitación requiere acuerdo.
- Diseño de constancia pendiente de Verónica; el campo participante usa el nombre de usuario almacenado. La incorporación tardía y la declaración de sesión celebrada conservan su estado propuesto.
- Las tres pantallas nuevas están en el repositorio como SVG; no se declara comprobada su incorporación al Figma compartido.
- La aceptación del incremento por la clienta sigue pendiente. El informe de tres páginas con 96 pruebas conserva el corte que se preparó para la primera revisión; este informe documenta los cambios posteriores.

## Uso de IA

Se utilizó ChatGPT (OpenAI) como apoyo para comparar ramas, detectar y corregir el defecto del programa de carga, preparar su regresión, ejecutar los guiones y redactar el resultado. Los conteos y mediciones proceden de ejecuciones guardadas.
