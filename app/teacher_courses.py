"""Habilitaciones por curso: aprovisionamiento confiable y consulta de solo lectura."""
from datetime import datetime, timezone


def initialize(db):
    db.executescript("""
        CREATE TABLE IF NOT EXISTS teacher_courses (
            course_id TEXT NOT NULL REFERENCES courses(id),
            teacher_id TEXT NOT NULL REFERENCES users(id),
            enabled_at TEXT NOT NULL,
            PRIMARY KEY (course_id, teacher_id)
        );
    """)


def enable(db, course_id, teacher_id):
    """Aprovisionamiento explícito del servidor/CLI; no es una operación pública."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM courses WHERE id=?", (course_id,)).fetchone() is None:
            raise ValueError("Curso inexistente.")
        if db.execute("SELECT 1 FROM users WHERE id=? AND role='teacher' AND active=1",
                      (teacher_id,)).fetchone() is None:
            raise ValueError("Se requiere un docente existente y activo.")
        db.execute("""INSERT INTO teacher_courses(course_id,teacher_id,enabled_at)
            VALUES (?,?,?) ON CONFLICT(course_id,teacher_id) DO NOTHING""",
            (course_id, teacher_id, datetime.now(timezone.utc).isoformat()))


def is_enabled(db, course_id, teacher_id):
    """No basta una cuenta activa: debe existir la habilitación para este curso."""
    return db.execute("""SELECT 1 FROM teacher_courses tc
        JOIN users u ON u.id=tc.teacher_id JOIN courses c ON c.id=tc.course_id
        WHERE tc.course_id=? AND tc.teacher_id=? AND u.role='teacher' AND u.active=1""",
        (course_id, teacher_id)).fetchone() is not None


def list_enabled(db, course_id):
    """Contrato para la interfaz de gestión: solo id y username de docentes habilitados."""
    return [dict(row) for row in db.execute("""SELECT u.id,u.username
        FROM teacher_courses tc JOIN users u ON u.id=tc.teacher_id
        JOIN courses c ON c.id=tc.course_id
        WHERE tc.course_id=? AND u.role='teacher' AND u.active=1
        ORDER BY u.username,u.id""", (course_id,))]
