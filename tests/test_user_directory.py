"""Registro de cuentas frente a habilitación explícita por curso."""
import unittest
from app import academics, courses, groups, user_directory as u


def actor(identifier, role, **scope):
    return dict(id=identifier, role=role, active=True, **scope)


class UserDirectoryTests(unittest.TestCase):
    def setUp(self):
        self.db = academics.connect(':memory:')
        self.addCleanup(self.db.close)
        self.director = actor('director', 'international_director')
        self.coord = actor('coord', 'country_coordinator', country='MX')
        self.admin = actor('admin', 'site_admin', country='MX', site_id='CDMX')
        for identifier, role, active, country in [('student','student',1,'CO'),('inactive','student',0,'MX'),('teacher','teacher',1,'ES'),('teacher-off','teacher',0,'MX')]:
            self.db.execute('INSERT INTO users(id,username,password_hash,salt,role,country,active) VALUES (?,?,?,?,?,?,?)', (identifier, identifier, 'not-a-password', 'salt', role, country, active))
        self.db.commit()
        self.db.execute("INSERT INTO users(id,username,password_hash,salt,role) VALUES ('director','director','!fixture','00','international_director')")
        self.db.commit()
        self.course = self.course_named('Curso A')
        self.other_course = self.course_named('Curso B')

    def course_named(self, name):
        c = courses.create(self.db, self.director, dict(name=name,description='Piloto', objectives='Aprender',attendance_min=80,grade_min=70))
        return courses.publish(self.db, self.director, c['id'])

    def test_only_existing_active_students_and_safe_fields(self):
        for staff in (self.director, self.coord, self.admin):
            rows = u.list_active_students(self.db, staff)
            self.assertEqual([r['id'] for r in rows], ['student'])
            self.assertEqual(set(rows[0]), {'id','username','country'})
            self.assertEqual(rows[0]['country'], 'CO')
            self.assertEqual(u.require_active_student(self.db, staff, 'student')['id'], 'student')
        for identifier in ('missing','inactive','teacher'):
            with self.assertRaises(ValueError):
                u.require_active_student(self.db, self.admin, identifier)

    def test_search_literal_and_reject_unauthorized_directory(self):
        self.assertEqual(len(u.list_active_students(self.db, self.admin, 'stud')), 1)
        self.assertEqual(u.list_active_students(self.db, self.admin, "' OR 1=1 --"), [])
        for account in (actor('student','student'), actor('teacher','teacher'), dict(self.admin,site_id='MAD')):
            with self.assertRaises(PermissionError):
                u.list_active_students(self.db, account)
        with self.assertRaises(ValueError):
            u.list_active_students(self.db, self.admin, limit=1000)

    def test_active_teacher_is_not_enabled_implicitly(self):
        self.assertEqual([r['id'] for r in u.list_active_teachers(self.db,self.coord)], ['teacher'])
        self.assertFalse(u.teacher_is_enabled(self.db,self.course['id'],'teacher'))
        self.assertEqual(u.list_enabled_teachers(self.db,self.coord,self.course['id']), [])

    def test_grant_specific_course_revoke_and_audit(self):
        cid = self.course['id']
        u.set_teacher_enabled(self.db,self.director,cid,'teacher',True)
        u.set_teacher_enabled(self.db,self.director,cid,'teacher',True)
        self.assertTrue(u.teacher_is_enabled(self.db,cid,'teacher'))
        self.assertFalse(u.teacher_is_enabled(self.db,self.other_course['id'],'teacher'))
        self.assertEqual([r['id'] for r in u.list_enabled_teachers(self.db,self.coord,cid)], ['teacher'])
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM teacher_course_events').fetchone()[0], 1)
        u.set_teacher_enabled(self.db,self.director,cid,'teacher',False)
        self.assertFalse(u.teacher_is_enabled(self.db,cid,'teacher'))
        events = self.db.execute('SELECT * FROM teacher_course_events ORDER BY id').fetchall()
        self.assertEqual((events[1]['before_enabled'],events[1]['after_enabled']), (1,0))
        self.assertEqual(events[1]['actor_id'],'director')

    def test_disabled_or_changed_role_cannot_pass_stored_grant(self):
        cid = self.course['id']
        u.set_teacher_enabled(self.db,self.director,cid,'teacher',True)
        with self.db:
            self.db.execute("UPDATE users SET active=0 WHERE id='teacher'")
        self.assertFalse(u.teacher_is_enabled(self.db,cid,'teacher'))
        with self.db:
            self.db.execute("UPDATE users SET active=1,role='student' WHERE id='teacher'")
        self.assertFalse(u.teacher_is_enabled(self.db,cid,'teacher'))

    def test_reject_invalid_grants_and_wrong_role(self):
        for identifier in ('missing','student','teacher-off'):
            with self.assertRaises(ValueError):
                u.set_teacher_enabled(self.db,self.director,self.course['id'],identifier,True)
        with self.assertRaises(ValueError):
            u.set_teacher_enabled(self.db,self.director,'missing','teacher',True)
        with self.assertRaises(PermissionError):
            u.set_teacher_enabled(self.db,self.coord,self.course['id'],'teacher',True)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM teacher_course_events').fetchone()[0], 0)

    def test_group_callback_rejects_active_without_grant_then_accepts_granted(self):
        def create():
            return groups.create(self.db,self.coord,self.course['id'],'Grupo','MX','CDMX','teacher',5,
                teacher_is_enabled=lambda cid,tid:u.teacher_is_enabled(self.db,cid,tid))
        with self.assertRaises(groups.GroupError):
            create()
        u.set_teacher_enabled(self.db,self.director,self.course['id'],'teacher',True)
        self.assertEqual(create()['teacher_id'],'teacher')

    def test_schema_upgrade_preserves_earlier_rows_without_auto_grants(self):
        u.initialize(self.db)
        u.initialize(self.db)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM users').fetchone()[0], 5)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM teacher_courses').fetchone()[0], 0)
