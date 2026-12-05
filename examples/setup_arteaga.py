"""Aprovisionamiento local explícito. Ejecutar con python -m examples.setup_arteaga."""
from app import database
import argparse
import getpass
import sqlite3
from contextlib import closing
from app import academics, auth, courses, groups, user_directory
from app.recorrido import DB
from app.presentacion import COURSE_NAME, LEGACY_COURSE

ACCOUNTS = [
    ('direccion', 'demo-director-ja', 'international_director', None, None),
    ('coordinacion_mx', 'demo-coord-ja', 'country_coordinator', 'MX', None),
    ('coordinacion_co', 'demo-coord-co', 'country_coordinator', 'CO', None),
    ('administracion_mx', 'demo-admin-ja', 'site_admin', 'MX', 'CDMX'),
    ('administracion_co', 'demo-admin-co', 'site_admin', 'CO', 'BOG'),
    ('docente', 'demo-teacher-ja', 'teacher', 'ES', None),
    ('estudiante_a', 'demo-student-ja', 'student', 'MX', None),
    ('estudiante_b', 'demo-student-b', 'student', 'CO', None),
]


def seed(db, password):
    for username, identifier, role, country, site in ACCOUNTS:
        if db.execute('SELECT 1 FROM users WHERE username=?', (username,)).fetchone() is None:
            auth.create_user(db, username, password, role, country, site, user_id=identifier)
    director = {'id': 'demo-director-ja', 'role': 'international_director', 'active': True}
    found = next((c for c in courses.list_courses(db, director) if c['name'] in (COURSE_NAME, LEGACY_COURSE)), None)
    if found is None:
        found = courses.create(db, director, dict(name=COURSE_NAME, description='Datos ficticios del piloto', objectives='Demostrar el recorrido integrado', attendance_min=80, grade_min=70))
        courses.publish(db, director, found['id'])
    if db.execute('SELECT 1 FROM teacher_courses WHERE course_id=? AND teacher_id=?', (found['id'], 'demo-teacher-ja')).fetchone() is None:
        user_directory.set_teacher_enabled(db, director, found['id'], 'demo-teacher-ja', True)
    for country, (site, _, _) in groups.SEDES.items():
        coordinator = {'id': 'demo-coord-ja' if country == 'MX' else 'demo-coord-co' if country == 'CO' else 'demo-coord-es', 'role': 'country_coordinator', 'country': country, 'active': True}
        found_group = next((g for g in groups.list_groups(db, director, found['id']) if g['country'] == country), None)
        if found_group is None:
            found_group = groups.create(db, coordinator, found['id'], 'Piloto '+country, country, site, 'demo-teacher-ja', 10, teacher_is_enabled=lambda cid, tid: user_directory.teacher_is_enabled(db, cid, tid))
            groups.set_price(db, director, found_group['id'], '350.00')
            groups.open_enrollment(db, coordinator, found_group['id'])


def import_sessions(db, path):
    """Importación opcional de la base anterior. Rechaza conflictos sin sobrescribir."""
    with closing(sqlite3.connect(path)) as old:
        old.row_factory = sqlite3.Row
        records = [dict(r) for r in old.execute('SELECT * FROM sesiones')]
    with db:
        database.begin_write(db)
        database.defer_foreign_keys(db)
        for row in records:
            if db.execute('SELECT 1 FROM groups WHERE id=?', (row['grupo_id'],)).fetchone() is None:
                raise ValueError('La sesión corresponde a un grupo desconocido: '+row['grupo_id'])
            current = db.execute('SELECT * FROM sesiones WHERE id=?', (row['id'],)).fetchone()
            row.setdefault('sesion_original_id', None)
            fields = ('id','grupo_id','nombre','sede','fecha_utc','enlace','estado','sesion_original_id')
            if current:
                if any(current[key] != row[key] for key in fields):
                    raise ValueError('Sesión en conflicto: '+row['id'])
                continue
            db.execute('INSERT INTO sesiones VALUES (?,?,?,?,?,?,?,?)', tuple(row[key] for key in fields))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--db', default=DB)
    parser.add_argument('--import-sessions')
    args = parser.parse_args()
    with closing(academics.connect(args.db)) as db:
        if args.import_sessions:
            import_sessions(db, args.import_sessions)
            print('Sesiones importadas conservando identificadores y referencias.')
        else:
            password = getpass.getpass('Contraseña local para cuentas ficticias nuevas (mínimo 12 caracteres): ')
            seed(db, password)
            print('Cuentas nuevas preparadas. Las existentes conservan su contraseña.')
            print(', '.join(account[0] for account in ACCOUNTS))


if __name__ == '__main__':
    main()
