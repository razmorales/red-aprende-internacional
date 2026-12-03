"""Migración de una copia SQLite actualizada y exclusivamente ficticia.

No copia tokens de login ni sobrescribe filas; destino vacío o repetición exacta.
Ejecutar sin usuarios conectados y después de respaldar ambos motores.
"""
import argparse
import os
import sqlite3
from pathlib import Path
from contextlib import closing
from app import academics, database, enrollments

TABLES = ('users', 'courses', 'course_events', 'teacher_courses', 'teacher_course_events',
          'groups', 'group_events', 'enrollments', 'payment_attempts', 'enrollment_events',
          'payment_events', 'sesiones', 'academic_groups', 'attendance', 'grades',
          'certificates', 'academic_events', 'academic_corrections')
KEYS = {'teacher_courses': ('course_id', 'teacher_id'),
        'attendance': ('session_id', 'student_id'),
        'grades': ('group_id', 'student_id'),
        'academic_groups': ('group_id',)}
EVENTS = ('course_events', 'teacher_course_events', 'group_events',
          'enrollment_events', 'payment_events', 'academic_events')
PARENTS = {'sesiones': 'sesion_original_id', 'certificates': 'previous_id'}


def ident(value):
    return '"' + value.replace('"', '""') + '"'


def ordered(rows, parent):
    if parent is None:
        return rows
    remaining = {row['id']: row for row in rows}
    emitted, result = set(), []
    while remaining:
        ready = [key for key, row in remaining.items()
                 if row[parent] is None or row[parent] in emitted]
        if not ready:
            raise ValueError('Referencia histórica huérfana o circular.')
        for key in ready:
            result.append(remaining.pop(key))
            emitted.add(key)
    return result


def migrate(source, db):
    if not database.is_postgres(db):
        raise ValueError('El destino debe ser PostgreSQL.')
    from psycopg import sql
    with closing(sqlite3.connect(Path(source).resolve().as_uri()+'?mode=ro', uri=True)) as old:
        old.row_factory = sqlite3.Row
        old.execute('BEGIN')
        if old.execute('PRAGMA integrity_check').fetchone()[0] != 'ok' or old.execute('PRAGMA foreign_key_check').fetchone():
            raise ValueError('La copia SQLite contiene inconsistencias.')
        counts = {}
        with database.atomic_write(db):
            for table in TABLES:
                cols = [r['name'] for r in old.execute(f'PRAGMA table_info({ident(table)})')]
                if not cols or set(cols) != database.column_names(db, table):
                    raise ValueError('Esquema SQLite no compatible en '+table+'; actualiza una copia antes de migrar.')
                rows = [dict(r) for r in old.execute('SELECT * FROM '+ident(table))]
                rows = ordered(rows, PARENTS.get(table))
                keys = KEYS.get(table, ('id',))
                condition = ' AND '.join(ident(k)+'=?' for k in keys)
                for row in rows:
                    existing = db.execute('SELECT * FROM '+ident(table)+' WHERE '+condition,
                                          tuple(row[k] for k in keys)).fetchone()
                    if existing is not None:
                        if dict(existing) != row:
                            raise ValueError('Conflicto de registros en '+table+'; no se sobrescribe.')
                        continue
                    fields = ','.join(ident(c) for c in cols)
                    marks = ','.join('?' for _ in cols)
                    db.execute('INSERT INTO '+ident(table)+' ('+fields+') VALUES ('+marks+')',
                               tuple(row[c] for c in cols))
                count = db.execute('SELECT COUNT(*) FROM '+ident(table)).fetchone()[0]
                if count != len(rows):
                    raise ValueError('El destino tiene datos adicionales en '+table+'.')
                counts[table] = count
            # Verificar reservas/pagos antes de confirmar. Los cupos vencidos no ocupan.
            at = enrollments.stamp(enrollments.instant())
            invalid = db.execute("""SELECT COUNT(*) FROM groups g WHERE g.capacity <
                (SELECT COUNT(*) FROM enrollments e WHERE e.group_id=g.id AND
                 (e.status='confirmed' OR (e.status='reserved' AND e.expires_at>?)))""", (at,)).fetchone()[0]
            duplicate = db.execute("""SELECT 1 FROM enrollments WHERE
                status='confirmed' OR (status='reserved' AND expires_at>?)
                GROUP BY group_id,student_id HAVING COUNT(*)>1 LIMIT 1""", (at,)).fetchone()
            missing = db.execute("""SELECT 1 FROM enrollments e LEFT JOIN payment_attempts p
                ON p.enrollment_id=e.id LEFT JOIN users u ON u.id=e.student_id
                WHERE p.id IS NULL OR u.id IS NULL LIMIT 1""").fetchone()
            if invalid or duplicate or missing:
                raise ValueError('La fuente contiene sobrecupos, duplicados o referencias incompletas.')
            for table in EVENTS:
                next_id = db.execute('SELECT COALESCE(MAX(id),0)+1 FROM '+ident(table)).fetchone()[0]
                db.raw.execute(sql.SQL('ALTER TABLE {} ALTER COLUMN id RESTART WITH {}').format(
                    sql.Identifier(table), sql.Literal(next_id)))
        return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--confirm-demo-only', action='store_true', required=True)
    args = parser.parse_args()
    url = os.environ.get('RAI_DATABASE_URL', '')
    if not database.is_postgres_url(url):
        raise SystemExit('Configura RAI_DATABASE_URL; no se admite destino SQLite.')
    if not args.source.is_file():
        raise SystemExit('La copia SQLite no existe.')
    with closing(academics.connect(url)) as db:
        print('Registros migrados/verificados:', migrate(args.source, db))
        print('Tokens de inicio de sesión no copiados; iniciar sesión nuevamente.')


if __name__ == '__main__':
    try:
        main()
    except database.DB_ERRORS:
        raise SystemExit('Migración fallida; revisa la copia y el destino sin mostrar secretos.')
