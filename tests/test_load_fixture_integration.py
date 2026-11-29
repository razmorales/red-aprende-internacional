"""El guion de carga debe preparar el registro docente compartido actual."""
import unittest
from app import enrollments, teacher_courses
from examples.load_fabian import seed, counts


class LoadFixtureIntegrationTests(unittest.TestCase):
    def test_load_seed_accepts_shared_teacher_registry(self):
        db = enrollments.connect(':memory:')
        self.addCleanup(db.close)
        seed(db)
        self.assertEqual(counts(db), dict(courses=100, groups=300,
                                        enrollments=3000, payment_attempts=3000))
        self.assertTrue(teacher_courses.is_enabled(db, 'load-course-000', 'load-teacher'))
        columns = {row['name'] for row in db.execute('PRAGMA table_info(teacher_courses)')}
        self.assertTrue({'enabled_at','enabled','changed_by','changed_at'} <= columns)
        self.assertEqual(db.execute('SELECT COUNT(*) FROM teacher_courses').fetchone()[0],100)
