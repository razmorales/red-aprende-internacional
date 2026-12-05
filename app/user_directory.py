"""Consultas de cuentas y habilitaciones explícitas por curso.

Recibe identidades resueltas por auth.resolve, igual que los módulos del piloto.
"""
from app import database
from app import groups, courses, teacher_courses


def initialize(db):
    teacher_courses.initialize(db)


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
    position = 'strpos' if database.is_postgres(db) else 'instr'
    return [dict(row) for row in db.execute(f'''
        SELECT id,username,country FROM users WHERE active=1 AND role='student'
        AND ({position}(lower(username),lower(?))>0 OR id=?) ORDER BY username,id LIMIT ?
    ''', (query.strip(), query.strip(), limit))]


def require_active_student(db, actor, student_id):
    """Validación de selección por ID. No sustituye autorización sobre una inscripción."""
    _staff(actor)
    row = db.execute("SELECT id,username,country FROM users WHERE id=? AND role='student' AND active=1", (student_id,)).fetchone()
    if row is None:
        raise ValueError('El estudiante no existe o no tiene una cuenta de estudiante activa.')
    return dict(row)


def teacher_is_enabled(db, course_id, teacher_id):
    """Consulta compartida por grupos y directorio; cuenta activa Y habilitación."""
    return teacher_courses.is_enabled(db, course_id, teacher_id)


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
    return teacher_courses.set_enabled(db, course_id, teacher_id, enabled, actor['id'])


def list_active_teachers(db, actor):
    """Candidatos del directorio; esta lista no acredita habilitación en un curso."""
    _staff(actor)
    return [dict(row) for row in db.execute("SELECT id,username,country FROM users WHERE role='teacher' AND active=1 ORDER BY username,id")]
