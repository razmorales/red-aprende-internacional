"""Consultas de cuentas y habilitaciones explícitas por curso.

Recibe identidades resueltas por auth.resolve, igual que los módulos del piloto.
"""
from app import groups, courses


def initialize(db):
    db.executescript('''
        CREATE TABLE IF NOT EXISTS teacher_courses (
            course_id TEXT NOT NULL REFERENCES courses(id),
            teacher_id TEXT NOT NULL REFERENCES users(id),
            enabled INTEGER NOT NULL CHECK(enabled IN (0,1)),
            changed_by TEXT NOT NULL, changed_at TEXT NOT NULL,
            PRIMARY KEY(course_id,teacher_id)
        );
        CREATE TABLE IF NOT EXISTS teacher_course_events (
            id INTEGER PRIMARY KEY, course_id TEXT NOT NULL REFERENCES courses(id),
            teacher_id TEXT NOT NULL REFERENCES users(id),
            before_enabled INTEGER, after_enabled INTEGER NOT NULL,
            actor_id TEXT NOT NULL, occurred_at TEXT NOT NULL
        );
    ''')


def _staff(actor):
    groups.identity(actor)
    if actor['role'] not in ('international_director', 'country_coordinator', 'site_admin'):
        raise PermissionError('Solo personal autorizado consulta el directorio.')
    if actor['role'] != 'international_director' and actor.get('country') not in groups.SEDES:
        raise PermissionError('La cuenta requiere país organizador válido.')
    if actor['role'] == 'site_admin' and actor.get('site_id') != groups.SEDES[actor['country']][0]:
        raise PermissionError('La cuenta requiere una sede válida de su país.')


def list_active_students(db, actor, query='', limit=100):
    """Directorio mínimo para buscar participantes, incluso residentes en otro país."""
    _staff(actor)
    if not isinstance(query, str) or type(limit) is not int or not 1 <= limit <= 100:
        raise ValueError('Consulta inválida; límite entre 1 y 100.')
    return [dict(row) for row in db.execute('''
        SELECT id,username,country FROM users WHERE active=1 AND role='student'
        AND (instr(lower(username),lower(?))>0 OR id=?) ORDER BY username,id LIMIT ?
    ''', (query.strip(), query.strip(), limit))]


def require_active_student(db, actor, student_id):
    """Validación de selección por ID. No sustituye autorización sobre una inscripción."""
    _staff(actor)
    row = db.execute("SELECT id,username,country FROM users WHERE id=? AND role='student' AND active=1", (student_id,)).fetchone()
    if row is None:
        raise ValueError('El estudiante no existe o no tiene una cuenta de estudiante activa.')
    return dict(row)


def teacher_is_enabled(db, course_id, teacher_id):
    """Callback confiable para groups.create. Activo Y habilitado en este curso."""
    return db.execute('''SELECT 1 FROM teacher_courses tc JOIN users u ON u.id=tc.teacher_id
        WHERE tc.course_id=? AND tc.teacher_id=? AND tc.enabled=1
        AND u.role='teacher' AND u.active=1''', (course_id, teacher_id)).fetchone() is not None


def list_enabled_teachers(db, actor, course_id):
    _staff(actor)
    courses.load(db, course_id)
    return [dict(row) for row in db.execute('''SELECT u.id,u.username,u.country
        FROM teacher_courses tc JOIN users u ON u.id=tc.teacher_id
        WHERE tc.course_id=? AND tc.enabled=1 AND u.role='teacher' AND u.active=1
        ORDER BY u.username,u.id''', (course_id,))]


def set_teacher_enabled(db, actor, course_id, teacher_id, enabled):
    """Propuesta de permiso del piloto: Dirección mantiene el registro por curso."""
    groups.identity(actor)
    if actor['role'] != 'international_director':
        raise PermissionError('Dirección Internacional registra las habilitaciones del piloto.')
    if type(enabled) is not bool:
        raise ValueError('Indica habilitar o deshabilitar.')
    with db:
        db.execute('BEGIN IMMEDIATE')
        courses.load(db, course_id)
        teacher = db.execute('SELECT role,active FROM users WHERE id=?', (teacher_id,)).fetchone()
        if teacher is None or teacher['role'] != 'teacher' or (enabled and not teacher['active']):
            raise ValueError('Se requiere un docente existente y activo para habilitarlo.')
        before = db.execute('SELECT enabled FROM teacher_courses WHERE course_id=? AND teacher_id=?', (course_id, teacher_id)).fetchone()
        if before is not None and bool(before['enabled']) == enabled:
            return
        at = groups.now()
        db.execute('''INSERT INTO teacher_courses VALUES (?,?,?,?,?)
            ON CONFLICT(course_id,teacher_id) DO UPDATE SET enabled=excluded.enabled,
            changed_by=excluded.changed_by,changed_at=excluded.changed_at''',
            (course_id, teacher_id, int(enabled), actor['id'], at))
        db.execute('''INSERT INTO teacher_course_events
            (course_id,teacher_id,before_enabled,after_enabled,actor_id,occurred_at)
            VALUES (?,?,?,?,?,?)''', (course_id, teacher_id, before['enabled'] if before else None,
                                    int(enabled), actor['id'], at))


def list_active_teachers(db, actor):
    """Candidatos del directorio; esta lista no acredita habilitación en un curso."""
    _staff(actor)
    return [dict(row) for row in db.execute("SELECT id,username,country FROM users WHERE role='teacher' AND active=1 ORDER BY username,id")]
