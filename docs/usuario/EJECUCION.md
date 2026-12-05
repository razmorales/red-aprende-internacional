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

Estudiante: inscripción y consulta propia. Administración de Sede: operación de su sede y emisión de constancias. Docente: registros de sus grupos asignados. Coordinación de País: apertura y cierre en su país, y autorización de correcciones. Dirección: alcance global. La autoridad definitiva de mantenimiento de habilitaciones sigue consultada a la clienta.
