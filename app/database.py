"""Adaptador deliberadamente pequeño para el SQL del piloto.

SQLite sigue disponible. PostgreSQL usa psycopg, conexiones independientes y
un bloqueo asesor transaccional por esquema para serializar las escrituras.
No traduce SQL arbitrario ni conecta por defecto a una base remota.
"""
import os
import re
import sqlite3
from contextlib import contextmanager
from urllib.parse import urlsplit, parse_qs

try:
    import psycopg
    from psycopg import sql
    from psycopg.pq import TransactionStatus
except ImportError:
    psycopg = None

DB_ERRORS = (sqlite3.Error,) + ((psycopg.Error,) if psycopg else ())
INTEGRITY_ERRORS = (sqlite3.IntegrityError,) + ((psycopg.IntegrityError,) if psycopg else ())
_LOCK_SEED = 502003
_test_factory = None


class Row(dict):
    """Compatibilidad con row['campo'], row[0] y dict(row)."""
    def __getitem__(self, key):
        if isinstance(key, (int, slice)):
            return tuple(self.values())[key]
        return super().__getitem__(key)


def _rows(cursor):
    names = [column.name for column in cursor.description] if cursor.description else []
    return lambda values: Row(zip(names, values))


def is_postgres(db):
    return isinstance(db, PostgresConnection)


def is_postgres_url(value):
    return str(value).startswith(('postgresql://', 'postgres://'))


def configured_path(default):
    url = os.environ.get('RAI_DATABASE_URL', '').strip()
    if url:
        if not is_postgres_url(url):
            raise ValueError('RAI_DATABASE_URL debe ser una URL PostgreSQL.')
        return url
    if os.environ.get('RAI_REQUIRE_POSTGRES') == '1':
        raise RuntimeError('Falta configurar RAI_DATABASE_URL.')
    return os.environ.get('RAI_DB_PATH', str(default))


def open_postgres(url, *, schema='public'):
    if psycopg is None:
        raise RuntimeError('Instala psycopg[binary] desde requirements.txt.')
    parsed = urlsplit(url)
    if not is_postgres_url(url) or not parsed.hostname:
        raise ValueError('URL PostgreSQL inválida.')
    if '-pooler' in parsed.hostname:
        raise ValueError('Usa el endpoint directo de Neon, no el pooler.')
    if parsed.hostname not in ('localhost', '127.0.0.1', '::1'):
        if parse_qs(parsed.query).get('sslmode', [''])[0] not in ('require', 'verify-ca', 'verify-full'):
            raise ValueError('La conexión remota requiere sslmode=require o superior.')
    raw = psycopg.connect(url, autocommit=True, row_factory=_rows, connect_timeout=10)
    try:
        raw.execute(sql.SQL('SET search_path TO {}').format(sql.Identifier(schema)))
        raw.execute("SET TIME ZONE 'UTC'")
        raw.execute("SET statement_timeout TO '60s'")
        raw.execute("SET lock_timeout TO '15s'")
        return PostgresConnection(raw)
    except BaseException:
        raw.close()
        raise


def connect(path):
    if is_postgres_url(path):
        return open_postgres(str(path))
    if _test_factory is not None:
        return _test_factory(path)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys = ON')
    return db


class PostgresConnection:
    def __init__(self, raw):
        self.raw = raw
        self._atomic = False

    @property
    def in_transaction(self):
        return self.raw.info.transaction_status != TransactionStatus.IDLE

    def begin_write(self):
        if self.in_transaction:
            if self._atomic:
                return
            raise RuntimeError('Ya existe una transacción activa.')
        self.raw.execute('BEGIN ISOLATION LEVEL READ COMMITTED')
        try:
            self.raw.execute('SELECT pg_advisory_xact_lock(hashtextextended(current_schema(), %s))', (_LOCK_SEED,))
        except BaseException:
            self.rollback()
            raise

    def _prepare(self, query, params):
        # Solo las sentencias estáticas y parametrizadas del repositorio usan ?.
        # Los valores nunca se interpolan en SQL.
        if params is None:
            return query, None
        return query.replace('%', '%%').replace('?', '%s'), params

    def execute(self, query, params=None):
        command = query.lstrip().split(None, 1)[0].upper()
        if command in ('INSERT', 'UPDATE', 'DELETE', 'CREATE', 'ALTER', 'DROP') and not self.in_transaction:
            self.begin_write()
        query, params = self._prepare(query, params)
        return self.raw.execute(query, params)

    def executemany(self, query, params):
        if not self.in_transaction:
            self.begin_write()
        query, _ = self._prepare(query, ())
        with self.raw.cursor() as cursor:
            cursor.executemany(query, params)

    def executescript(self, script):
        # Los scripts de esquema del piloto contienen DDL simple, sin cuerpos PL/pgSQL.
        with self:
            if not self.in_transaction:
                self.begin_write()
            for statement in script.split(';'):
                if statement.strip():
                    self.execute(statement)

    def commit(self):
        if self.in_transaction:
            self.raw.execute('COMMIT')

    def rollback(self):
        if self.in_transaction:
            self.raw.execute('ROLLBACK')

    def __enter__(self):
        return self

    def __exit__(self, kind, value, traceback):
        if self._atomic:
            # El propietario de atomic_write confirma o revierte toda la operación.
            return False
        if kind is None:
            try:
                self.commit()
            except BaseException:
                self.rollback()
                raise
        else:
            self.rollback()
        return False

    def close(self):
        self.raw.close()


def begin_write(db):
    if is_postgres(db):
        db.begin_write()
    else:
        db.execute('BEGIN IMMEDIATE')


@contextmanager
def atomic_write(db):
    """Operación de mantenimiento PG que incluye llamadas de negocio anidadas."""
    if not is_postgres(db):
        raise ValueError('atomic_write se reserva para PostgreSQL.')
    db.begin_write()
    db._atomic = True
    try:
        yield db
        db.commit()
    except BaseException:
        db.rollback()
        raise
    finally:
        db._atomic = False


def ensure_schema(db, key, initializer):
    """Migraciones versionadas; no ejecutar DDL en cada consulta PostgreSQL."""
    if not is_postgres(db):
        return initializer(db)
    def installed():
        return table_exists(db, 'rai_schema_versions') and db.execute(
            'SELECT 1 FROM rai_schema_versions WHERE version=?', (key,)).fetchone() is not None
    if installed():
        return
    with atomic_write(db):
        db.execute('CREATE TABLE IF NOT EXISTS rai_schema_versions(version TEXT PRIMARY KEY)')
        if not installed():
            initializer(db)
            db.execute('INSERT INTO rai_schema_versions(version) VALUES (?)', (key,))


def schema_script(db, script):
    if is_postgres(db):
        # IDs de eventos generados por el servidor; IDs de dominio siguen siendo texto.
        script = re.sub(r'\bid INTEGER PRIMARY KEY\b',
                        'id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY', script)
        script = re.sub(r'\b(price_minor|amount_minor) INTEGER\b', r'\1 BIGINT', script)
        # Mantener cadenas ISO UTC y orden binario de fechas; no alterar JSON de auditoría.
        script = re.sub(r'\b(\w+_at|fecha_utc) TEXT\b', r'\1 TEXT COLLATE "C"', script)
        script = script.replace('REFERENCES sesiones(id)', 'REFERENCES sesiones(id) DEFERRABLE INITIALLY IMMEDIATE')
    db.executescript(script)


def column_names(db, table):
    if is_postgres(db):
        return {r[0] for r in db.execute(
            'SELECT column_name FROM information_schema.columns WHERE table_schema=current_schema() AND table_name=?',
            (table,))}
    if not re.fullmatch(r'[a-z_][a-z_0-9]*', table):
        raise ValueError('Nombre de tabla inválido.')
    return {r['name'] for r in db.execute(f'PRAGMA table_info({table})')}


def table_exists(db, table):
    if is_postgres(db):
        return db.execute('SELECT 1 FROM information_schema.tables WHERE table_schema=current_schema() AND table_name=?',
                          (table,)).fetchone() is not None
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone() is not None


def defer_foreign_keys(db):
    if is_postgres(db):
        db.execute('SET CONSTRAINTS ALL DEFERRED')
    else:
        db.execute('PRAGMA defer_foreign_keys=ON')


def testing_postgres():
    return _test_factory is not None


def version_info(db):
    if is_postgres(db):
        return {'engine': 'PostgreSQL', 'version': db.execute('SHOW server_version').fetchone()[0]}
    return {'engine': 'SQLite', 'version': sqlite3.sqlite_version, 'sqlite': sqlite3.sqlite_version}
