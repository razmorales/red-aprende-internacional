
import sqlite3
from datetime import datetime, timezone
from urllib.parse import urlsplit
from uuid import uuid4
from pathlib import Path

from app.horarios import convertir_horario

BASE_DATOS = str(Path(__file__).resolve().parents[1] / "sesiones_demo.sqlite3")


def conectar():
    conexion = sqlite3.connect(BASE_DATOS)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def inicializar_bd():
    conexion = conectar()

    try:
        with conexion:
            conexion.execute("""
                CREATE TABLE IF NOT EXISTS sesiones (
                    id TEXT PRIMARY KEY,
                    grupo_id TEXT NOT NULL,
                    nombre TEXT NOT NULL,
                    sede TEXT NOT NULL,
                    fecha_utc TEXT NOT NULL,
                    enlace TEXT NOT NULL,
                    estado TEXT NOT NULL DEFAULT 'PROGRAMADA',
                    CHECK (
                        estado IN (
                            'PROGRAMADA',
                            'CANCELADA',
                            'CELEBRADA'
                        )
                    )
                )
            """)
    finally:
        conexion.close()


def registrar_sesion(grupo_id, nombre, sede,
                     fecha_hora, enlace):

    if not grupo_id.strip() or not nombre.strip():
        raise ValueError(
            "El grupo y el nombre son obligatorios."
        )

    url = urlsplit(enlace)

    if url.scheme != "https" or not url.hostname:
        raise ValueError(
            "El enlace debe ser una dirección HTTPS válida."
        )

    horario = convertir_horario(
        fecha_hora, sede, sede
    )

    fecha_utc = horario.astimezone(
        timezone.utc
    ).isoformat()

    identificador = str(uuid4())
    conexion = conectar()

    try:
        with conexion:
            conexion.execute("""
                INSERT INTO sesiones (
                    id, grupo_id, nombre, sede,
                    fecha_utc, enlace, estado
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                identificador,
                grupo_id.strip(),
                nombre.strip(),
                sede,
                fecha_utc,
                enlace,
                "PROGRAMADA"
            ))
    finally:
        conexion.close()

    return identificador


def consultar_sesiones():
    conexion = conectar()

    try:
        filas = conexion.execute("""
            SELECT * FROM sesiones
            ORDER BY fecha_utc
        """).fetchall()

        return [dict(fila) for fila in filas]

    finally:
        conexion.close()


def cancelar_sesion(sesion_id):
    conexion = conectar()

    try:
        with conexion:
            resultado = conexion.execute("""
                UPDATE sesiones
                SET estado = 'CANCELADA'
                WHERE id = ?
                AND estado = 'PROGRAMADA'
            """, (sesion_id,))

            return resultado.rowcount == 1

    finally:
        conexion.close()


if __name__ == "__main__":
    inicializar_bd()
    print("Base de datos de sesiones creada correctamente.")



def actualizar_estructura():
    """Agrega la referencia a la sesión original."""

    inicializar_bd()
    conexion = conectar()

    try:
        with conexion:
            conexion.execute("BEGIN IMMEDIATE")

            columnas = conexion.execute(
                "PRAGMA table_info(sesiones)"
            ).fetchall()

            nombres = [col["name"] for col in columnas]

            if "sesion_original_id" not in nombres:
                conexion.execute("""
                    ALTER TABLE sesiones
                    ADD COLUMN sesion_original_id TEXT
                    REFERENCES sesiones(id)
                """)

            conexion.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS
                idx_sesion_original
                ON sesiones(sesion_original_id)
            """)

    finally:
        conexion.close()


def reprogramar_sesion(sesion_id, nueva_fecha, enlace):
    """Crea una nueva sesión conservando la original."""

    actualizar_estructura()

    url = urlsplit(enlace)

    if url.scheme != "https" or not url.hostname:
        raise ValueError("El enlace debe utilizar HTTPS.")

    conexion = conectar()

    try:
        conexion.execute("PRAGMA foreign_keys = ON")

        with conexion:
            conexion.execute("BEGIN IMMEDIATE")

            original = conexion.execute("""
                SELECT * FROM sesiones WHERE id = ?
            """, (sesion_id,)).fetchone()

            if original is None:
                raise ValueError("La sesión no existe.")

            if original["estado"] != "CANCELADA":
                raise ValueError(
                    "Primero debes cancelar la sesión."
                )

            existente = conexion.execute("""
                SELECT id FROM sesiones
                WHERE sesion_original_id = ?
            """, (sesion_id,)).fetchone()

            if existente:
                raise ValueError(
                    "Esta sesión ya fue reprogramada."
                )

            horario = convertir_horario(
                nueva_fecha,
                original["sede"],
                original["sede"]
            )

            fecha_utc = horario.astimezone(
                timezone.utc
            ).isoformat()

            if fecha_utc == original["fecha_utc"]:
                raise ValueError(
                    "Selecciona una fecha u hora diferente."
                )

            nuevo_id = str(uuid4())

            conexion.execute("""
                INSERT INTO sesiones (
                    id, grupo_id, nombre, sede,
                    fecha_utc, enlace, estado,
                    sesion_original_id
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                nuevo_id,
                original["grupo_id"],
                original["nombre"],
                original["sede"],
                fecha_utc,
                enlace,
                "PROGRAMADA",
                sesion_id
            ))

        return nuevo_id

    finally:
        conexion.close()
