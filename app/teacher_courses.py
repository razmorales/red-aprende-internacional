"""Registro compartido de habilitaciones por curso para grupos y directorio."""
from app import database
from datetime import datetime, timezone


def initialize(db):
    database.ensure_schema(db, 'teacher-courses-v1', _initialize)


def _initialize(db):
    database.schema_script(db, '''
        CREATE TABLE IF NOT EXISTS teacher_courses (
            course_id TEXT NOT NULL REFERENCES courses(id),
            teacher_id TEXT NOT NULL REFERENCES users(id),
            enabled_at TEXT NOT NULL,
            enabled INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1)),
            changed_by TEXT, changed_at TEXT,
            PRIMARY KEY(course_id,teacher_id)
        );
        CREATE TABLE IF NOT EXISTS teacher_course_events (
            id INTEGER PRIMARY KEY, course_id TEXT NOT NULL REFERENCES courses(id),
            teacher_id TEXT NOT NULL REFERENCES users(id),
            before_enabled INTEGER, after_enabled INTEGER NOT NULL,
            actor_id TEXT NOT NULL, occurred_at TEXT NOT NULL
        );
    ''')
    with db:
        database.begin_write(db)
        columns = database.column_names(db, 'teacher_courses')
        additions = {'enabled_at': 'TEXT', 'enabled': 'INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1))',
                     'changed_by': 'TEXT', 'changed_at': 'TEXT'}
        for name, definition in additions.items():
            if name not in columns:
                db.execute(f'ALTER TABLE teacher_courses ADD COLUMN {name} {definition}')
        at = datetime.now(timezone.utc).isoformat()
        db.execute('''UPDATE teacher_courses SET
            enabled_at=COALESCE(enabled_at,changed_at,?),
            changed_at=COALESCE(changed_at,enabled_at,?)
            WHERE enabled_at IS NULL OR changed_at IS NULL''', (at, at))


def set_enabled(db, course_id, teacher_id, enabled, actor_id='server-provisioning'):
    """Operación interna. La pantalla aplica autorización antes de invocarla."""
    if type(enabled) is not bool:
        raise ValueError('Indica habilitar o deshabilitar.')
    with db:
        database.begin_write(db)
        if db.execute('SELECT 1 FROM courses WHERE id=?', (course_id,)).fetchone() is None:
            raise ValueError('Curso inexistente.')
        teacher = db.execute('SELECT role,active FROM users WHERE id=?', (teacher_id,)).fetchone()
        if teacher is None or teacher['role'] != 'teacher' or (enabled and not teacher['active']):
            raise ValueError('Se requiere un docente existente y activo para habilitarlo.')
        before = db.execute('SELECT enabled FROM teacher_courses WHERE course_id=? AND teacher_id=?', (course_id, teacher_id)).fetchone()
        if before is not None and bool(before['enabled']) == enabled:
            return
        at = datetime.now(timezone.utc).isoformat()
        db.execute('''INSERT INTO teacher_courses
            (course_id,teacher_id,enabled_at,enabled,changed_by,changed_at) VALUES (?,?,?,?,?,?)
            ON CONFLICT(course_id,teacher_id) DO UPDATE SET
            enabled=excluded.enabled,changed_by=excluded.changed_by,changed_at=excluded.changed_at,
            enabled_at=CASE WHEN excluded.enabled=1 THEN excluded.enabled_at ELSE teacher_courses.enabled_at END''',
            (course_id,teacher_id,at,int(enabled),actor_id,at))
        db.execute('''INSERT INTO teacher_course_events
            (course_id,teacher_id,before_enabled,after_enabled,actor_id,occurred_at) VALUES (?,?,?,?,?,?)''',
            (course_id,teacher_id,before['enabled'] if before else None,int(enabled),actor_id,at))


def enable(db, course_id, teacher_id):
    """Aprovisionamiento explícito de servidor/CLI, compatible con Fabián."""
    return set_enabled(db,course_id,teacher_id,True)


def is_enabled(db, course_id, teacher_id):
    return db.execute('''SELECT 1 FROM teacher_courses tc
        JOIN users u ON u.id=tc.teacher_id JOIN courses c ON c.id=tc.course_id
        WHERE tc.course_id=? AND tc.teacher_id=? AND tc.enabled=1
        AND u.role='teacher' AND u.active=1''', (course_id,teacher_id)).fetchone() is not None


def list_enabled(db, course_id):
    return [dict(row) for row in db.execute('''SELECT u.id,u.username
        FROM teacher_courses tc JOIN users u ON u.id=tc.teacher_id
        JOIN courses c ON c.id=tc.course_id
        WHERE tc.course_id=? AND tc.enabled=1 AND u.role='teacher' AND u.active=1
        ORDER BY u.username,u.id''', (course_id,))]
