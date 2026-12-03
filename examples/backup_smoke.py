"""Comprobación de backup/restore solo en dos bases locales descartables de CI."""
import argparse
import json
from pathlib import Path
from datetime import datetime, timezone
from contextlib import closing
from app import academics, enrollments, payments, courses, database
from examples.migrate_sqlite_to_postgres import TABLES

SOURCE = 'postgresql://postgres@127.0.0.1:5432/rai_backup_source'
RESTORED = 'postgresql://postgres@127.0.0.1:5432/rai_backup_restored'
STUDENT = dict(id='demo-student-ja', role='student', active=True, country='MX')
DIRECTOR = dict(id='demo-director-ja', role='international_director', active=True)
ADMIN = dict(id='demo-admin-ja', role='site_admin', active=True, country='MX', site_id='CDMX')
COORD = dict(id='demo-coord-ja', role='country_coordinator', active=True, country='MX')
TEACHER = dict(id='demo-teacher-ja', role='teacher', active=True, country='ES')


def prepare():
    with closing(academics.connect(SOURCE)) as db:
        gid = db.execute("SELECT id FROM groups WHERE country='MX'").fetchone()[0]
        clock = lambda: datetime(2026, 11, 1, 0, 0, tzinfo=timezone.utc)
        item = enrollments.reserve(db, STUDENT, gid, clock=clock)
        payments.respond(db, STUDENT, item['payment']['id'], 'approved', clock=clock)
        sid = academics.create_session(db, ADMIN, gid, 'Sesión ficticia', datetime(2026, 11, 2, 10, 0), 'https://example.org')
        academics.set_session_state(db, ADMIN, sid, 'CELEBRADA')
        academics.record(db, TEACHER, gid, STUDENT['id'], 'attendance', True, sid)
        academics.record(db, TEACHER, gid, STUDENT['id'], 'grade', 90)
        academics.close_group(db, COORD, gid)
        academics.issue(db, ADMIN, gid, STUDENT['id'])
        print('Datos ficticios de las cuatro tareas preparados para respaldo.')


def rows(db, table):
    return sorted(json.dumps(dict(row), sort_keys=True, ensure_ascii=False)
                  for row in db.execute('SELECT * FROM "'+table+'"'))


def verify(output):
    with closing(academics.connect(SOURCE)) as original, closing(academics.connect(RESTORED)) as restored:
        counts = {}
        for table in TABLES:
            a, b = rows(original, table), rows(restored, table)
            if a != b:
                raise AssertionError('Diferencia en '+table)
            counts[table] = len(b)
        gid = restored.execute("SELECT id FROM groups WHERE country='MX'").fetchone()[0]
        result = academics.result(restored, STUDENT, gid, STUDENT['id'])
        assert result['eligible'] and result['certificate']
        # Verifica también que la secuencia de auditoría permita nuevas escrituras.
        before = restored.execute('SELECT MAX(id) FROM course_events').fetchone()[0]
        courses.create(restored, DIRECTOR, dict(name='Prueba posterior', description='Backup', objectives='Secuencia', attendance_min=80, grade_min=70))
        assert restored.execute('SELECT MAX(id) FROM course_events').fetchone()[0] > before
        report = dict(engine=database.version_info(restored), table_counts=counts,
                      all_business_rows_equal=True, eligible_certificate=True,
                      subsequent_write=True, limitation='Bases descartables del servicio CI; no Neon ni navegador.')
        Path(output).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print('Respaldo/restauración: registros y secuencia verificados.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('prepare', 'verify'))
    parser.add_argument('--output', default='backup_restore.json')
    args = parser.parse_args()
    if args.operation == 'prepare':
        prepare()
    else:
        verify(args.output)
