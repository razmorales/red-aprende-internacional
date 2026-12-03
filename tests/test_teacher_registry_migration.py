"""Compatibilidad entre los formatos persistentes de Fabián y Arteaga."""
from app import database
import sqlite3
import unittest
from app import teacher_courses


class TeacherRegistryMigrationTests(unittest.TestCase):
    def database(self, definition):
        db=database.connect(':memory:')
        self.addCleanup(db.close)
        db.executescript("CREATE TABLE courses(id TEXT PRIMARY KEY); CREATE TABLE users(id TEXT PRIMARY KEY,username TEXT,role TEXT,active INTEGER); INSERT INTO courses VALUES ('c'); INSERT INTO users VALUES ('t','docente','teacher',1);")
        db.execute('CREATE TABLE teacher_courses ('+definition+')')
        db.commit()  # La preparación del esquema debe terminar antes de la migración PG.
        return db

    def test_fabian_grant_preserves_date_and_becomes_revocable(self):
        db=self.database('course_id TEXT,teacher_id TEXT,enabled_at TEXT NOT NULL,PRIMARY KEY(course_id,teacher_id)')
        db.execute("INSERT INTO teacher_courses VALUES ('c','t','2026-11-28T12:00:00+00:00')")
        db.commit()
        teacher_courses.initialize(db)
        teacher_courses.initialize(db)
        self.assertTrue(teacher_courses.is_enabled(db,'c','t'))
        self.assertEqual(db.execute('SELECT enabled_at FROM teacher_courses').fetchone()[0],'2026-11-28T12:00:00+00:00')
        self.assertIsNone(db.execute('SELECT changed_by FROM teacher_courses').fetchone()[0])
        teacher_courses.set_enabled(db,'c','t',False,'director')
        self.assertFalse(teacher_courses.is_enabled(db,'c','t'))
        teacher_courses.enable(db,'c','t')
        self.assertTrue(teacher_courses.is_enabled(db,'c','t'))

    def test_arteaga_revocation_survives_migration_and_reopening(self):
        db=self.database('course_id TEXT,teacher_id TEXT,enabled INTEGER NOT NULL,changed_by TEXT NOT NULL,changed_at TEXT NOT NULL,PRIMARY KEY(course_id,teacher_id)')
        db.execute("INSERT INTO teacher_courses VALUES ('c','t',0,'director','2026-11-28T12:00:00+00:00')")
        db.commit()
        teacher_courses.initialize(db)
        self.assertFalse(teacher_courses.is_enabled(db,'c','t'))
        self.assertEqual(db.execute('SELECT changed_by FROM teacher_courses').fetchone()[0],'director')
        teacher_courses.set_enabled(db,'c','t',True,'director')
        self.assertTrue(teacher_courses.is_enabled(db,'c','t'))
        teacher_courses.initialize(db)
        self.assertEqual(db.execute('SELECT COUNT(*) FROM teacher_courses').fetchone()[0],1)
        self.assertEqual(db.execute('SELECT COUNT(*) FROM teacher_course_events').fetchone()[0],1)

    def test_empty_old_table_does_not_grant_teacher_by_account_activity(self):
        db=self.database('course_id TEXT,teacher_id TEXT,enabled_at TEXT NOT NULL,PRIMARY KEY(course_id,teacher_id)')
        teacher_courses.initialize(db)
        self.assertFalse(teacher_courses.is_enabled(db,'c','t'))
        self.assertEqual(teacher_courses.list_enabled(db,'c'),[])
