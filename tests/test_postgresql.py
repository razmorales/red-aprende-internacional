"""Pruebas nuevas de PostgreSQL; excluidas de la suite SQLite histórica."""
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from app import academics, auth, database, enrollments, courses, groups
from examples.setup_postgresql import pending_accounts, seed_demo
from test_db_support import snapshot


@unittest.skipUnless(database.testing_postgres(), 'Requiere laboratorio PostgreSQL')
class PostgresTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'pg.sqlite3'
        self.db = academics.connect(self.path)
        self.addCleanup(self.db.close)

    def test_schema_version_and_reopen(self):
        director = dict(id='director', role='international_director', active=True)
        course = courses.create(self.db, director, dict(name='Persistencia', description='Prueba', objectives='Reinicio', attendance_min=80, grade_min=70))
        with closing(academics.connect(self.path)) as reopened:
            self.assertEqual(courses.load(reopened, course['id']), course)
            self.assertEqual(reopened.execute('SELECT COUNT(*) FROM course_events').fetchone()[0], 1)
            self.assertTrue(database.is_postgres(reopened))

    def test_independent_connections_wait_for_write_lock(self):
        ready = Event()
        entered = Event()
        def contender():
            with closing(database.connect(self.path)) as other:
                ready.set()
                with other:
                    database.begin_write(other)
                    entered.set()
        with ThreadPoolExecutor(max_workers=1) as pool:
            database.begin_write(self.db)
            try:
                future = pool.submit(contender)
                self.assertTrue(ready.wait(5))
                self.assertFalse(entered.wait(.15))
            finally:
                self.db.rollback()
            future.result(timeout=10)
            self.assertTrue(entered.is_set())

    def test_lock_timeout_rolls_back_and_connection_reusable(self):
        import psycopg
        with closing(database.connect(self.path)) as other:
            other.raw.execute("SET lock_timeout TO '100ms'")
            database.begin_write(self.db)
            try:
                with self.assertRaises(psycopg.errors.LockNotAvailable):
                    database.begin_write(other)
                self.assertFalse(other.in_transaction)
            finally:
                self.db.rollback()
            with other:
                database.begin_write(other)
                self.assertTrue(other.in_transaction)

    def test_seed_idempotent_and_passwords_distinct(self):
        with database.atomic_write(self.db):
            passwords = {row[0]: 'test-only-'+row[0]+'-unique' for row in pending_accounts(self.db)}
            seed_demo(self.db, passwords)
        before = snapshot(self.db)
        with database.atomic_write(self.db):
            self.assertEqual(pending_accounts(self.db), [])
            seed_demo(self.db, {})
        self.assertEqual(snapshot(self.db), before)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM groups').fetchone()[0], 3)
        for username, password in passwords.items():
            token = auth.login(self.db, username, password)
            self.assertEqual(auth.resolve(self.db, token)['username'], username)
            auth.logout(self.db, token)

    def test_migration_from_current_sqlite_preserves_ids_and_events(self):
        from examples.migrate_sqlite_to_postgres import migrate
        source = Path(self.tmp.name)/'source.sqlite3'
        director = dict(id='director', role='international_director', active=True)
        data = dict(name='Migración', description='Prueba', objectives='Conservar historial', attendance_min=80, grade_min=70)
        factory = database._test_factory
        try:
            database._test_factory = None
            with closing(academics.connect(source)) as old:
                item = courses.create(old, director, data)
                courses.publish(old, director, item['id'])
        finally:
            database._test_factory = factory
        first = migrate(source, self.db)
        self.assertEqual(first['courses'], 1)
        self.assertEqual(first['course_events'], 2)
        self.assertEqual(courses.load(self.db, item['id'])['status'], 'published')
        before = snapshot(self.db)
        self.assertEqual(migrate(source, self.db), first)
        self.assertEqual(snapshot(self.db), before)
        courses.create(self.db, director, dict(data, name='Después'))
        self.assertEqual(self.db.execute('SELECT MAX(id) FROM course_events').fetchone()[0], 3)
        with self.assertRaises(ValueError):
            migrate(source, self.db)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM courses').fetchone()[0], 2)
