# Entrega de Luis Antonio Arteaga Lázaro

> Corte vigente: [integración del PR #6, 143 pruebas aprobadas](INTEGRACION_PR6_2026-11-29.md). El directorio, las habilitaciones por curso y la descarga PDF ya están conectados. Siguen por confirmar quién mantiene las habilitaciones, qué ocurre con los grupos existentes al revocar la habilitación de su docente y la revisión del diseño de constancia por Verónica.

## Preparación y ejecución

Requiere Python 3.12 y las dependencias existentes del repositorio. Desde la raíz:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m examples.setup_arteaga
python -m streamlit run interfaz.py
```

El aprovisionamiento pide una contraseña local de al menos 12 caracteres para las cuentas ficticias nuevas. Las cuentas existentes conservan su contraseña. No se publica la contraseña en GitHub. Cuentas disponibles: `direccion`, `coordinacion_mx`, `coordinacion_co`, `administracion_mx`, `administracion_co`, `docente`, `estudiante_a` y `estudiante_b`. El docente reside en España y tiene grupos asignados en el piloto, por lo que permite comprobar el acceso por asignación y no por residencia.

La aplicación usa `rai_integracion_demo.sqlite3`. Para una base distinta se puede definir `RAI_DB_PATH` antes de iniciarla. Los módulos de Python reciben la identidad resuelta por el servidor mediante `auth.resolve`. No se admite un perfil escogido por el navegador como identidad.

Las sesiones nuevas y sus registros académicos se guardan en la misma base que grupos e inscripciones. Para importar sesiones antiguas, conservando grupo, identificador y referencia a la original:

```bash
python -m examples.setup_arteaga --import-sessions sesiones_demo.sqlite3
```

La importación se rechaza si hay grupos desconocidos o sesiones en conflicto. Una segunda ejecución con datos iguales no crea duplicados. El archivo anterior se conserva. Las funciones de `app/sesiones.py` permanecen para compatibilidad de los consumidores anteriores; la aplicación autenticada utiliza las operaciones autorizadas de `app/academics.py`.

## Demostración manual del recorrido

1. Entrar como `estudiante_a`, consultar el grupo y su importe, solicitar inscripción y simular pago aprobado. Repetir como `estudiante_b` en el mismo grupo.
2. Entrar como `administracion_mx` y registrar sesiones vinculadas al grupo. La fecha debe corresponder a sesiones posteriores a la inscripción para que resulten aplicables. Marcar celebradas las que realmente se realizaron. Para preparar una demostración histórica reproducible, usar los datos sintéticos de las pruebas automatizadas, cuyo reloj de inscripción está fijado explícitamente.
3. Consultar la misma sesión desde México, Colombia y España. Cancelar una sesión programada y comprobar que desaparece el acceso. Reprogramarla con otra fecha y conservar la original cancelada.
4. Entrar como `docente`. Registrar asistencia y nota final de ambos estudiantes. Antes del cierre, una modificación requiere motivo y queda en el historial. Para cinco sesiones celebradas, usar cuatro asistencias y nota 70 para el primero, tres asistencias y nota 70 para el segundo.
5. Entrar como `coordinacion_mx`. Cerrar académicamente cuando todas las sesiones estén celebradas o canceladas y todos los estudiantes confirmados tengan registros completos. Un país distinto y un registro faltante bloquean el cierre.
6. Entrar como `administracion_mx`, abrir Constancias y seleccionar cada estudiante. El primero obtiene folio único y el segundo recibe el motivo concreto de rechazo. Repetir la emisión del primero conserva el mismo folio.
7. En Grupos, Administración de México puede modificar el cupo de un grupo propio. Intentar el identificador de un grupo de Colombia rechaza la operación. Dirección consulta grupos de todos los países, sin asumir permisos de edición adicionales.
8. Tras el cierre, el docente solicita una corrección y su motivo. Coordinación del país autoriza y el docente solicitante aplica únicamente el valor autorizado. Se conserva el cierre. Una constancia afectada se invalida y la nueva, si vuelve a cumplir, se vincula a la anterior.

## Pruebas reproducibles

```bash
python -m unittest discover -s tests -v
```

Las pruebas usan bases temporales y datos ficticios. El resultado completo queda en `docs/evidencias/pruebas_arteaga.txt`. La prueba Streamlit AppTest verifica pantallas sin sustituir la revisión visual en navegador. La revisión por otro integrante y la demostración con Verónica se registran por separado.

## Decisiones técnicas propuestas y aspectos por confirmar

- Cuenta local con una contraseña de al menos 12 caracteres, derivación PBKDF2-HMAC-SHA256 con sal aleatoria y 600000 iteraciones. Sesiones revocables con duración máxima de ocho horas. Son decisiones técnicas del piloto, pendientes de revisión del equipo. Referencia técnica: https://docs.python.org/3/library/hashlib.html#hashlib.pbkdf2_hmac
- Aprovisionamiento desde consola y un perfil por cuenta. La combinación de varios perfiles requiere un acuerdo adicional.
- Administración de Sede marca una sesión como celebrada. Se evita marcar sesiones futuras. La responsabilidad exacta de declarar la celebración necesita confirmación del equipo y la cliente.
- Para determinar qué sesiones debía atender cada estudiante se usa la fecha de confirmación de su inscripción. En registros antiguos sin evento de confirmación se utiliza la fecha de solicitud conservada. Esta política de incorporación tardía es una propuesta pendiente de validación.
- El incremento del 29 de noviembre permite descargar PDF de la constancia vigente con los datos y folio existentes. El diseño reutiliza la propuesta de Gaytán y queda pendiente de revisión de Verónica.
- No se han medido carga ni satisfacción con la cliente. El inicio de sesión local requiere revisión adicional antes de un despliegue público, incluida la política de intentos de acceso y recuperación de cuentas.

## Publicación y revisión

Rama local `feature/luis-antonio-acceso-constancias`, basada en `develop` (5372c81d319f64c176f62580e0718754ea8c5e2d). GitHub identificó `Luis-Arteagaa`, pero devolvió 403 al crear la rama mediante la integración. La creación de la rama se reintentó con el permiso actualizado y la publicación se completó. La revisión por otro integrante queda pendiente. El paquete conserva un parche y los commits locales para publicar sin reconstruir los cambios.

## Publicar los commits conservados en el paquete

El archivo `Arteaga.bundle` contiene el historial Git y la rama completa. Desde la carpeta que contiene el bundle:

```bash
git clone Arteaga.bundle arteaga-trabajo
cd arteaga-trabajo
git switch feature/luis-antonio-acceso-constancias
git remote set-url origin https://github.com/razmorales/red-aprende-internacional.git
git push -u origin feature/luis-antonio-acceso-constancias
```

El push requiere una cuenta autorizada en el repositorio. Los parches del directorio `parches` permiten revisar cada commit por separado. No incluir las bases SQLite locales ni contraseñas en el envío.

## Prueba continua del mismo estudiante

El caso `test_mismo_estudiante_desde_inscripcion_hasta_constancia` conserva los identificadores de estudiante y grupo desde la inscripción hasta la consulta de constancia. Consulta [las precondiciones y resultados esperados](PRUEBA_INICIO_FIN_ARTEAGA.md). El corte actual registra 94 pruebas aprobadas, incluidas tres pruebas de pantallas.

## PDF y registro de participantes/habilitaciones

La nueva página Usuarios y habilitaciones consulta estudiantes existentes activos y registra habilitaciones docentes por curso. La cuenta activa y la habilitación son requisitos distintos. Dirección mantiene el registro como propuesta del piloto. El aprovisionamiento habilita explícitamente a su docente para su curso de muestra. Consulta [el contrato de integración y el antecedente de 114 pruebas](ARTEAGA_PDF_DIRECTORIO_2026-11-29.md). La descarga genera el PDF al pulsar, revalidando token y folio vigentes.
