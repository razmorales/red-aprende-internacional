"""Escenarios de aceptación de Arteaga. Bases temporales y reloj de inscripción fijo."""
from app import database
from test_db_support import fail_write
import sqlite3
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from examples.fixture_accounts import seed_users
from app import teacher_courses
from app import academics as a, auth, courses, enrollments, groups, payments
from app.academic_ui import change_session


def actor(identifier, role, **scope):
    return dict(id=identifier, role=role, active=True, **scope)


class AcademicTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = str(Path(tmp.name) / 'test.sqlite3')
        self.db = a.connect(self.path)
        self.addCleanup(self.db.close)
        self.director = actor('director', 'international_director')
        self.coord = actor('coordinator', 'country_coordinator', country='MX')
        self.admin = actor('admin', 'site_admin', country='MX', site_id='CDMX')
        self.other = actor('other-admin', 'site_admin', country='CO', site_id='BOG')
        self.teacher = actor('teacher', 'teacher', country='ES')
        self.student = actor('student', 'student')
        self.student_b = actor('student-b', 'student')
        c = courses.create(self.db, self.director, dict(name='Curso', description='Piloto', objectives='Aprender', attendance_min=80, grade_min=70))
        courses.publish(self.db, self.director, c['id'])
        seed_users(self.db, [(self.student['id'], 'student'), (self.student_b['id'], 'student'), ('third', 'student')])
        auth.create_user(self.db, 'docente', 'Prueba-local-2026', 'teacher', 'ES', user_id='teacher')
        teacher_courses.enable(self.db, c['id'], 'teacher')
        self.group = groups.create(self.db, self.coord, c['id'], 'Grupo', 'MX', 'CDMX', 'teacher', 5, teacher_is_enabled=lambda cid, tid: True)
        self.gid = self.group['id']
        groups.set_price(self.db, self.director, self.gid, '350.00')
        groups.open_enrollment(self.db, self.coord, self.gid)
        self.start = datetime(2026, 11, 1, tzinfo=timezone.utc)
        for student in (self.student, self.student_b):
            r = enrollments.reserve(self.db, student, self.gid, clock=lambda: self.start)
            payments.respond(self.db, student, r['payment']['id'], 'approved', clock=lambda: self.start)

    def sessions(self, count=5):
        ids = []
        for n in range(count):
            sid = a.create_session(self.db, self.admin, self.gid, 'Sesión '+str(n), datetime(2026, 11, 5+n, 18), 'https://example.org/sesion')
            change_session(self.db, self.admin, sid, 'CELEBRADA')
            ids.append(sid)
        return ids

    def complete(self, ids, present=4, grade=70):
        for index, student in enumerate((self.student, self.student_b)):
            for n, sid in enumerate(ids):
                a.record(self.db, self.teacher, self.gid, student['id'], 'attendance', bool(n < present if index == 0 else n < 3), sid)
            a.record(self.db, self.teacher, self.gid, student['id'], 'grade', grade)

    def test_admin_other_site_cannot_modify_and_data_unchanged(self):
        before = dict(self.db.execute('SELECT * FROM groups WHERE id=?', (self.gid,)).fetchone())
        events = self.db.execute('SELECT COUNT(*) FROM group_events').fetchone()[0]
        enrollments.set_capacity(self.db, self.admin, self.gid, 6)
        permitted = groups.load(self.db, self.gid)
        self.assertEqual(permitted['capacity'], 6)
        with self.assertRaises(PermissionError):
            enrollments.set_capacity(self.db, self.other, self.gid, 99)
        self.assertEqual(groups.load(self.db, self.gid), permitted)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM group_events').fetchone()[0], events+1)
        self.assertNotEqual(before['capacity'], permitted['capacity'])
        self.assertEqual(len(groups.list_groups(self.db, self.director)), 1)

    def test_cancelled_not_absence_and_rescheduled_counted_once(self):
        ids = self.sessions(4)
        cancelled = a.create_session(self.db, self.admin, self.gid, 'Quinta', datetime(2026,11,15,18), 'https://example.org')
        change_session(self.db, self.admin, cancelled, 'CANCELADA')
        self.complete(ids, present=4)
        state = a.result(self.db, self.student, self.gid, 'student')
        self.assertEqual((state['present'], state['total'], state['attendance']), (4,4,'100'))
        with self.assertRaises(ValueError):
            a.record(self.db, self.teacher, self.gid, 'student', 'attendance', False, cancelled)
        new = a.create_session(self.db, self.admin, self.gid, 'Quinta', datetime(2026,11,16,18), 'https://example.org', cancelled)
        change_session(self.db, self.admin, new, 'CELEBRADA')
        a.record(self.db, self.teacher, self.gid, 'student', 'attendance', False, new)
        state = a.result(self.db, self.student, self.gid, 'student')
        self.assertEqual((state['present'], state['total'], state['attendance']), (4,5,'80'))
        self.assertEqual(a.session(self.db, new)['sesion_original_id'], cancelled)
        with self.assertRaises(ValueError):
            a.create_session(self.db, self.admin, self.gid, 'Otra', datetime(2026,11,17,18), 'https://example.org', cancelled)

    def test_zero_held_blocks_certificate_even_with_high_grade(self):
        self.complete([], grade=100)
        a.close_group(self.db, self.coord, self.gid)
        self.assertEqual(a.result(self.db, self.student, self.gid, 'student')['attendance'], 'Asistencia no calculable')
        with self.assertRaisesRegex(ValueError, 'Asistencia no calculable'):
            a.issue(self.db, self.admin, self.gid, 'student')
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM certificates').fetchone()[0], 0)

    def test_two_students_and_idempotent_certificate(self):
        self.complete(self.sessions())
        a.close_group(self.db, self.coord, self.gid)
        cert = a.issue(self.db, self.admin, self.gid, 'student')
        self.assertEqual(a.issue(self.db, self.admin, self.gid, 'student')['id'], cert['id'])
        with self.assertRaisesRegex(ValueError, 'Asistencia inferior'):
            a.issue(self.db, self.admin, self.gid, 'student-b')
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM certificates').fetchone()[0], 1)
        self.assertEqual(cert['course_name'], 'Curso')

    def test_grade_below_threshold_rejected(self):
        self.complete(self.sessions(), present=5, grade='69.99')
        a.close_group(self.db, self.coord, self.gid)
        with self.assertRaisesRegex(ValueError, 'Calificación inferior'):
            a.issue(self.db, self.admin, self.gid, 'student')

    def test_attendance_not_rounded_up(self):
        self.complete(self.sessions(6), present=4, grade=100)
        # Umbral sintético cercano para comprobar comparación sin redondeo.
        with self.db:
            self.db.execute("UPDATE courses SET attendance_min='66.67'")
        state = a.result(self.db, self.student, self.gid, 'student')
        self.assertIn('Asistencia inferior al mínimo', state['reasons'])

    def test_closure_requires_all_records_and_same_country(self):
        ids = self.sessions(1)
        with self.assertRaises(ValueError):
            a.close_group(self.db, self.coord, self.gid)
        self.complete(ids)
        with self.assertRaises(PermissionError):
            a.close_group(self.db, actor('co','country_coordinator',country='CO'), self.gid)
        self.assertFalse(a.closed(self.db, self.gid))
        a.close_group(self.db, self.coord, self.gid)
        self.assertTrue(a.closed(self.db, self.gid))

    def test_planned_sessions_block_closure(self):
        a.create_session(self.db, self.admin, self.gid, 'Pendiente', datetime(2026,11,5), 'https://example.org')
        self.complete([])
        with self.assertRaisesRegex(ValueError, 'sesiones pendientes'):
            a.close_group(self.db, self.coord, self.gid)

    def test_student_and_unassigned_teacher_cannot_record(self):
        sid = self.sessions(1)[0]
        for unauthorized in (self.student, self.admin, actor('other','teacher')):
            with self.assertRaises(PermissionError):
                a.record(self.db, unauthorized, self.gid, 'student', 'attendance', True, sid)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM attendance').fetchone()[0], 0)

    def test_revocation_blocks_captures_and_preserves_records(self):
        from test_db_support import snapshot
        sid = self.sessions(1)[0]
        a.record(self.db, self.teacher, self.gid, 'student', 'attendance', True, sid)
        a.record(self.db, self.teacher, self.gid, 'student', 'grade', 70)
        teacher_courses.set_enabled(self.db, self.group['course_id'], 'teacher', False, 'director')
        before = snapshot(self.db)
        for field, value, session_id in [('grade', 80, None), ('attendance', False, sid)]:
            with self.assertRaisesRegex(PermissionError, 'habilitación'):
                a.record(self.db, self.teacher, self.gid, 'student', field, value, session_id, 'Cambio')
        self.assertEqual(snapshot(self.db), before)

    def test_replacement_continues_with_existing_records_and_authorship(self):
        sid = self.sessions(1)[0]
        a.record(self.db, self.teacher, self.gid, 'student', 'attendance', True, sid)
        a.record(self.db, self.teacher, self.gid, 'student', 'grade', 70)
        old_events = [dict(r) for r in self.db.execute('SELECT * FROM academic_events ORDER BY id')]
        cid = self.group['course_id']
        teacher_courses.set_enabled(self.db, cid, 'teacher', False, 'director')
        auth.create_user(self.db, 'sustituto', 'Prueba-local-2026', 'teacher', user_id='replacement')
        teacher_courses.set_enabled(self.db, cid, 'replacement', True, 'director')
        after = a.replace_teacher(self.db, self.coord, self.gid, 'replacement', 'Revocación y relevo')
        self.assertEqual(after['teacher_id'], 'replacement')
        self.assertEqual(a.value_at(self.db, self.gid, 'student', 'attendance', sid), '1')
        self.assertEqual(a.value_at(self.db, self.gid, 'student', 'grade'), '70')
        self.assertEqual([dict(r) for r in self.db.execute('SELECT * FROM academic_events ORDER BY id')][:len(old_events)], old_events)
        substitute = actor('replacement', 'teacher')
        a.record(self.db, substitute, self.gid, 'student', 'grade', 80, reason='Revisión de evaluación')
        self.assertEqual(a.value_at(self.db, self.gid, 'student', 'grade'), '80')
        self.assertEqual(self.db.execute("SELECT actor_id FROM academic_events WHERE action='grade' ORDER BY id DESC LIMIT 1").fetchone()[0], 'replacement')
        with self.assertRaises(PermissionError):
            a.record(self.db, self.teacher, self.gid, 'student', 'grade', 90, reason='Intento del revocado')

    def test_replacement_requires_scope_current_authorization_and_open_group(self):
        from test_db_support import snapshot
        auth.create_user(self.db, 'sustituto', 'Prueba-local-2026', 'teacher', user_id='replacement')
        before = snapshot(self.db)
        with self.assertRaises(ValueError):
            a.replace_teacher(self.db, self.coord, self.gid, 'replacement', 'Sin habilitación')
        with self.assertRaises(PermissionError):
            a.replace_teacher(self.db, actor('co', 'country_coordinator', country='CO'), self.gid, 'teacher', 'Otro país')
        self.assertEqual(snapshot(self.db), before)
        teacher_courses.set_enabled(self.db, self.group['course_id'], 'replacement', True, 'director')
        self.complete(self.sessions(1))
        a.close_group(self.db, self.coord, self.gid)
        with self.assertRaisesRegex(ValueError, 'cerrado'):
            a.replace_teacher(self.db, self.coord, self.gid, 'replacement', 'Grupo concluido')

    def test_student_cannot_read_another_student(self):
        with self.assertRaises(PermissionError):
            a.result(self.db, self.student, self.gid, 'student-b')

    def test_preclose_correction_requires_reason_and_has_history(self):
        self.complete(self.sessions())
        with self.assertRaises(ValueError):
            a.record(self.db, self.teacher, self.gid, 'student', 'grade', 90)
        a.record(self.db, self.teacher, self.gid, 'student', 'grade', 90, reason='Corrección de captura')
        row = self.db.execute("SELECT * FROM academic_events WHERE action='grade' ORDER BY id DESC LIMIT 1").fetchone()
        self.assertIn('70', row['before_json'])
        self.assertIn('90', row['after_json'])
        self.assertEqual(row['actor_id'], 'teacher')

    def test_authorized_correction_invalidates_and_links_certificate(self):
        self.complete(self.sessions())
        a.close_group(self.db, self.coord, self.gid)
        first = a.issue(self.db, self.admin, self.gid, 'student')
        with self.assertRaises(ValueError):
            a.record(self.db, self.teacher, self.gid, 'student', 'grade', 90, reason='Corrección')
        request = a.request_correction(self.db, self.teacher, self.gid, 'student', 'grade', 90, 'Acta corregida')
        with self.assertRaises(PermissionError):
            a.apply_correction(self.db, self.teacher, request)
        with self.assertRaises(PermissionError):
            a.authorize_correction(self.db, actor('teacher','country_coordinator',country='MX'), request)
        a.authorize_correction(self.db, self.coord, request)
        a.apply_correction(self.db, self.teacher, request)
        second = a.issue(self.db, self.admin, self.gid, 'student')
        self.assertEqual(second['previous_id'], first['id'])
        self.assertTrue(a.closed(self.db, self.gid))
        self.assertIsNotNone(self.db.execute('SELECT invalidated_at FROM certificates WHERE id=?', (first['id'],)).fetchone()[0])
        row = a.correction(self.db, request)
        self.assertEqual((row['requested_by'],row['authorized_by'],row['executed_by']), ('teacher','coordinator','teacher'))
        with self.assertRaises(ValueError):
            a.apply_correction(self.db, self.teacher, request)

    def test_correction_below_minimum_prevents_reissue(self):
        self.complete(self.sessions())
        a.close_group(self.db, self.coord, self.gid)
        a.issue(self.db, self.admin, self.gid, 'student')
        request = a.request_correction(self.db, self.teacher, self.gid, 'student', 'grade', 60, 'Error de captura')
        a.authorize_correction(self.db, self.coord, request)
        a.apply_correction(self.db, self.teacher, request)
        with self.assertRaisesRegex(ValueError,'Calificación inferior'):
            a.issue(self.db, self.admin, self.gid, 'student')

    def test_closed_group_blocks_session_and_new_enrollment(self):
        self.complete([])
        a.close_group(self.db, self.coord, self.gid)
        with self.assertRaises(ValueError):
            a.create_session(self.db, self.admin, self.gid, 'Nueva', datetime(2026,11,5), 'https://example.org')
        with self.assertRaises(enrollments.EnrollmentError):
            enrollments.reserve(self.db, actor('third','student'), self.gid)

    def test_invalid_grade_does_not_modify(self):
        for invalid in ('nan', 'inf', -1, 101, True):
            with self.assertRaises(ValueError):
                a.record(self.db, self.teacher, self.gid, 'student', 'grade', invalid)
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM grades').fetchone()[0], 0)

    def test_other_site_cannot_cancel_session(self):
        sid = a.create_session(self.db, self.admin, self.gid, 'Sesión', datetime(2026,11,5), 'https://example.org')
        with self.assertRaises(PermissionError):
            change_session(self.db, self.other, sid, 'CANCELADA')
        self.assertEqual(a.session(self.db, sid)['estado'], 'PROGRAMADA')


    def test_concurrent_emission_returns_one_certificate(self):
        from concurrent.futures import ThreadPoolExecutor
        self.complete(self.sessions())
        a.close_group(self.db, self.coord, self.gid)
        def emit(_):
            db = a.connect(self.path)
            try:
                return a.issue(db, self.admin, self.gid, 'student')['id']
            finally:
                db.close()
        with ThreadPoolExecutor(max_workers=2) as pool:
            identifiers = list(pool.map(emit, range(2)))
        self.assertEqual(identifiers[0], identifiers[1])
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM certificates').fetchone()[0], 1)

    def test_import_old_sessions_preserves_records_and_rejects_conflict(self):
        from examples.setup_arteaga import import_sessions
        path = str(Path(self.path).with_name('old.sqlite3'))
        old = sqlite3.connect(path)
        old.execute('CREATE TABLE sesiones(id,grupo_id,nombre,sede,fecha_utc,enlace,estado)')
        old.execute('INSERT INTO sesiones VALUES (?,?,?,?,?,?,?)', ('old',self.gid,'Antigua','México','2026-11-10T00:00:00+00:00','https://example.org','CANCELADA'))
        old.commit()
        import_sessions(self.db, path)
        import_sessions(self.db, path)
        self.assertEqual(a.session(self.db, 'old')['estado'], 'CANCELADA')
        self.assertEqual(self.db.execute('SELECT COUNT(*) FROM sesiones').fetchone()[0], 1)
        old.execute("UPDATE sesiones SET nombre='Conflicto'")
        old.commit()
        old.close()
        with self.assertRaises(ValueError):
            import_sessions(self.db, path)
        self.assertEqual(a.session(self.db, 'old')['nombre'], 'Antigua')

    def test_failed_audit_rolls_back_academic_change(self):
        with self.db:
            fail_write(self.db, 'reject_academic_audit', 'academic_events', 'INSERT')
        with self.assertRaises(database.INTEGRITY_ERRORS):
            a.record(self.db, self.teacher, self.gid, 'student', 'grade', 100)
        self.assertIsNone(a.value_at(self.db, self.gid, 'student', 'grade'))

    def test_closure_identifies_student_and_exact_missing_records(self):
        sid = self.sessions(1)[0]
        with self.assertRaises(ValueError) as error:
            a.close_group(self.db, self.coord, self.gid)
        for expected in ('student', 'student-b', sid, 'asistencia', 'calificación final'):
            self.assertIn(expected, str(error.exception))
        self.assertFalse(a.closed(self.db, self.gid))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM academic_events WHERE action='closed'").fetchone()[0], 0)

    def test_closure_identifies_pending_session(self):
        sid = a.create_session(self.db, self.admin, self.gid, 'Taller pendiente', datetime(2026,11,5), 'https://example.org')
        with self.assertRaises(ValueError) as error:
            a.close_group(self.db, self.coord, self.gid)
        self.assertIn(sid, str(error.exception))
        self.assertIn('Taller pendiente', str(error.exception))
        self.assertFalse(a.closed(self.db, self.gid))
