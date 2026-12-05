"""Regresión de RF-002, RF-003 y DAT-007: llamadas directas sin interfaz."""
from app import database
from test_db_support import snapshot
import unittest
from datetime import datetime, timezone
from app import courses, enrollments, groups, teacher_courses
from examples.fixture_accounts import seed_users

D = dict(id='director', active=True, role='international_director')
C = dict(id='coord', active=True, role='country_coordinator', country='MX')
DATA = dict(name='Curso', description='Prueba', objectives='Validar', attendance_min=80, grade_min=70)
START = datetime(2026, 11, 29, 16, tzinfo=timezone.utc)


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.db = enrollments.connect(':memory:')
        self.addCleanup(self.db.close)
        self.cid = courses.create(self.db, D, DATA)['id']
        courses.publish(self.db, D, self.cid)
        self.other = courses.create(self.db, D, dict(DATA, name='Otro curso'))['id']
        courses.publish(self.db, D, self.other)
        seed_users(self.db, [('student', 'student'), ('inactive-student', 'student'),
                             ('teacher', 'teacher'), ('other-teacher', 'teacher'),
                             ('inactive-teacher', 'teacher'), ('wrong-role', 'site_admin')])
        teacher_courses.enable(self.db, self.cid, 'teacher')
        teacher_courses.enable(self.db, self.other, 'other-teacher')
        teacher_courses.enable(self.db, self.cid, 'inactive-teacher')
        with self.db:
            self.db.execute("UPDATE users SET active=0 WHERE id IN ('inactive-student','inactive-teacher')")
        self.group = self.create('teacher')
        groups.set_price(self.db, D, self.group['id'], '350')
        groups.open_enrollment(self.db, C, self.group['id'])

    def create(self, tid, callback=None):
        return groups.create(self.db, C, self.cid, 'Grupo', 'MX', 'CDMX', tid, 2,
                             teacher_is_enabled=callback)

    def actor(self, uid):
        return dict(id=uid, role='student', active=True)

    def snapshot(self):
        return (snapshot(self.db), enrollments._occupied(
            self.db, self.group['id'], enrollments.stamp(START)))

    def rejected_student(self, uid):
        before = self.snapshot()
        with self.assertRaises(PermissionError):
            enrollments.reserve(self.db, self.actor(uid), self.group['id'], clock=lambda: START)
        self.assertEqual(self.snapshot(), before)

    def rejected_teacher(self, uid, callback=lambda c,t: True):
        before = self.snapshot()
        with self.assertRaises(groups.GroupError):
            self.create(uid, callback)
        self.assertEqual(self.snapshot(), before)

    def test_existing_active_student(self):
        result = enrollments.reserve(self.db, self.actor('student'), self.group['id'], clock=lambda: START)
        self.assertEqual(result['enrollment']['status'], 'reserved')
        self.assertEqual(result['payment']['status'], 'pending')
        self.assertEqual(self.snapshot()[1], 1)

    def test_unknown_student(self):
        self.rejected_student('unknown')

    def test_inactive_student_despite_active_actor(self):
        self.rejected_student('inactive-student')

    def test_nonstudent_account_despite_student_actor(self):
        self.rejected_student('teacher')

    def test_enabled_teacher(self):
        item = self.create('teacher', lambda c,t: teacher_courses.is_enabled(self.db,c,t))
        self.assertEqual(item['teacher_id'], 'teacher')
        self.assertEqual(item['status'], 'draft')

    def test_teacher_enabled_only_for_another_course(self):
        self.rejected_teacher('other-teacher')

    def test_inactive_teacher(self):
        self.rejected_teacher('inactive-teacher')

    def test_unknown_teacher(self):
        self.rejected_teacher('unknown')

    def test_non_teacher_account(self):
        self.rejected_teacher('student')

    def test_callback_can_deny_but_not_override_database(self):
        self.rejected_teacher('teacher', lambda c,t: False)

    def test_list_only_enabled_active_teachers_for_course(self):
        before = self.snapshot()
        self.assertEqual([x['id'] for x in teacher_courses.list_enabled(self.db,self.cid)], ['teacher'])
        self.assertEqual([x['id'] for x in teacher_courses.list_enabled(self.db,self.other)], ['other-teacher'])
        self.assertEqual(teacher_courses.list_enabled(self.db,'unknown'), [])
        self.assertEqual(self.snapshot(), before)

    def test_enable_rejects_invalid_references(self):
        before = self.snapshot()
        for cid, tid in ((self.cid,'unknown'),(self.cid,'student'),(self.cid,'inactive-teacher'),('unknown','teacher')):
            with self.subTest(cid=cid,tid=tid), self.assertRaises(ValueError):
                teacher_courses.enable(self.db,cid,tid)
        self.assertEqual(self.snapshot(), before)


if __name__ == '__main__':
    unittest.main()
