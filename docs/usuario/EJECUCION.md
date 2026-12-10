# Ejecutar Red Aprende Internacional

## Requisitos

Python 3.12 y las dependencias de requirements.txt. Trabajar desde la raíz del repositorio. Los datos del piloto son ficticios y los pagos son simulados.

## Desarrollo local con SQLite

```sh
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m examples.setup_arteaga
python -m streamlit run interfaz.py --server.address 127.0.0.1
```

El aprovisionamiento solicita la contraseña de las cuentas ficticias. No usar credenciales reales ni publicarlas. Las cuentas y roles del piloto se describen en [LEEME_ARTEAGA](../LEEME_ARTEAGA.md). `RAI_DB_PATH` permite elegir una base SQLite local. Si el entorno contiene `RAI_DATABASE_URL`, se utiliza PostgreSQL: no dejar una conexión remota configurada al preparar pruebas locales por accidente.

## Piloto publicado con PostgreSQL

La adaptación del [PR #9](https://github.com/razmorales/red-aprende-internacional/pull/9) ya está integrada. Los comandos PostgreSQL pueden ejecutarse desde `main` o `develop`. La aplicación publicada conserva la rama de despliegue como origen, sin cambiar su conexión privada.

Entrada: `streamlit_app.py`, Python 3.12. Configurar en los secretos privados del servicio:

```toml
RAI_DATABASE_URL = "CONEXION_PRIVADA_POSTGRESQL"
RAI_REQUIRE_POSTGRES = "1"
```

Sustituir el marcador por la conexión real; el marcador no es una conexión válida. Para Neon se requiere el endpoint directo, sin `-pooler`, y SSL. No copiar credenciales al repositorio, documentos ni capturas. El servicio no debe iniciar con SQLite si falla PostgreSQL.

La base del piloto ya está aprovisionada. No ejecutar otra preparación ni crear otra base para acceder a la aplicación publicada. El inicio de sesión utiliza el usuario ficticio y su contraseña, no el nombre del archivo que las contiene.

Para instalar una instancia de pruebas nueva, seguir [las instrucciones técnicas de PostgreSQL](../Implementacion_PostgreSQL_Despliegue_Fabian.md). Las migraciones y restauraciones requieren destinos aislados, comprobación de la copia y configuración privada.

## Comprobar el código

```sh
python -m unittest discover -s tests -v
python -m examples.revision_veronica
```

La suite normal usa bases temporales. Las comprobaciones PostgreSQL requieren `RAI_TEST_DATABASE_URL` de laboratorio: consultar [postgres_lab.py](https://github.com/razmorales/red-aprende-internacional/blob/feature/despliegue-postgresql-fabian/examples/postgres_lab.py). No ejecutar cargas sobre el piloto compartido para sustituir las pruebas aisladas.

## Roles durante el recorrido

Estudiante: inscripción y consulta propia. Administración de Sede: operación de su sede y emisión de constancias. Docente: registros de sus grupos asignados con habilitación vigente. Coordinación de País: apertura, relevo docente y cierre en su país, y autorización de correcciones. Dirección Internacional registra y revoca las habilitaciones por curso, conforme a la decisión confirmada el 8 de diciembre. La revocación bloquea nuevas capturas; se conservan los registros y su autoría. En Grupos, Coordinación puede asignar un sustituto habilitado para continuar.

## Si la página está suspendida

Abrir de nuevo [la dirección del piloto](https://red-aprende-internacional-3bp8eub5w7ldjecb8duslw.streamlit.app/). Si aparece el aviso de inactividad, pulsar «Yes, get this app back up!» y esperar el arranque; después iniciar sesión. Si el arranque tarda, evitar reenviar inscripciones o pagos y consultar primero el estado de la operación. Las credenciales se entregan por un canal privado, nunca dentro de este manual público.

Streamlit puede suspender aplicaciones gratuitas sin tráfico durante doce horas. El arranque puede tardar y no se promete disponibilidad continua. Si hay un error persistente, el responsable revisa Manage app y los registros del servicio; no se debe crear otra base ni cambiar las credenciales para intentar recuperar una sesión. [Documentación del servicio](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app).

Reiniciar Streamlit borra su memoria de trabajo; puede ser necesario volver a iniciar sesión. Los registros confirmados se almacenan en PostgreSQL en Neon, no en el disco temporal de Streamlit. La suspensión del cómputo de Neon no es una eliminación de su almacenamiento. Esto no sustituye los respaldos ni cubre una eliminación de la base o el agotamiento de cuotas. [Separación de cómputo y almacenamiento](https://neon.com/storage). La persistencia del mismo folio, inscripción, pago y moneda se comprobó tras un reinicio en el recorrido del 5 de diciembre.

## Consultar la versión y el estado de una constancia

Después de entrar, abrir «Información del piloto» al pie de la página. El identificador de cuarenta caracteres corresponde a la copia ejecutada. Contrastar ese valor con la versión registrada en el informe. En Constancias, elegir el grupo y consultar el folio vigente; descargar vuelve a validar identidad, vigencia y criterios académicos. Verónica aceptó el diseño el 8 de diciembre y el piloto d36d62d el día 9; el alcance de ambas decisiones se registra en la [minuta de aceptación](../validacion/Minuta_2026-12-09.md).
