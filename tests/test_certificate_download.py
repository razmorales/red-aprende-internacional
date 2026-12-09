"""Descarga real, folios e invalidaciones con las reglas académicas actuales."""
from io import BytesIO
import unittest
from unittest.mock import patch
from pypdf import PdfReader
from app import academics as a
from app.certificate_pdf import render_pdf


class CertificateDownloadTests(unittest.TestCase):
    def setUp(self):
        from test_academics import AcademicTests
        self.case = AcademicTests('test_two_students_and_idempotent_certificate')
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        c = self.case
        c.complete(c.sessions())
        a.close_group(c.db, c.coord, c.gid)
        self.item = a.issue(c.db, c.admin, c.gid, 'student')

    def text(self, data):
        reader = PdfReader(BytesIO(data))
        self.assertEqual(len(reader.pages), 1)
        return reader.pages[0].extract_text()

    def test_student_and_site_admin_download_existing_folio(self):
        c = self.case
        before = c.db.execute('SELECT COUNT(*) FROM certificates').fetchone()[0]
        for actor in (c.admin, c.student):
            data = a.download_certificate(c.db, actor, self.item['id'])
            self.assertTrue(data.startswith(b'%PDF-'))
            for field in ('id', 'student_name', 'course_name', 'group_name'):
                self.assertIn(self.item[field], self.text(data))
        self.assertEqual(a.issue(c.db, c.admin, c.gid, 'student')['id'], self.item['id'])
        self.assertEqual(c.db.execute('SELECT COUNT(*) FROM certificates').fetchone()[0], before)

    def test_other_student_other_site_and_inactive_actor_rejected(self):
        c = self.case
        for actor in (c.student_b, c.other, dict(c.admin, active=False)):
            with self.assertRaises(PermissionError):
                a.download_certificate(c.db, actor, self.item['id'])

    def test_invalidated_old_copy_cannot_be_downloaded_and_new_links_previous(self):
        c = self.case
        request = a.request_correction(c.db, c.teacher, c.gid, 'student', 'grade', 90, 'Acta corregida')
        a.authorize_correction(c.db, c.coord, request)
        a.apply_correction(c.db, c.teacher, request)
        with self.assertRaisesRegex(ValueError, 'invalidada'):
            a.download_certificate(c.db, c.student, self.item['id'])
        new = a.issue(c.db, c.admin, c.gid, 'student')
        self.assertEqual(new['previous_id'], self.item['id'])
        self.assertNotEqual(new['id'], self.item['id'])
        self.assertIn(new['id'], self.text(a.download_certificate(c.db, c.student, new['id'])))
        self.assertEqual(a.issue(c.db, c.admin, c.gid, 'student')['id'], new['id'])

    def test_correction_below_minimum_blocks_issue_and_download(self):
        c = self.case
        request = a.request_correction(c.db, c.teacher, c.gid, 'student', 'grade', 60, 'Corrección')
        a.authorize_correction(c.db, c.coord, request)
        a.apply_correction(c.db, c.teacher, request)
        with self.assertRaises(ValueError):
            a.issue(c.db, c.admin, c.gid, 'student')
        with self.assertRaises(ValueError):
            a.download_certificate(c.db, c.student, self.item['id'])
        with self.assertRaises(ValueError):
            a.download_certificate(c.db, c.student, 'folio-no-emitido')

    def test_renderer_failure_does_not_create_or_replace_folio(self):
        c = self.case
        before = list(c.db.execute('SELECT * FROM certificates'))
        with patch('app.certificate_pdf.render_pdf', side_effect=ValueError('Fallo de generación')):
            with self.assertRaises(ValueError):
                a.download_certificate(c.db, c.student, self.item['id'])
        self.assertEqual(list(c.db.execute('SELECT * FROM certificates')), before)

    def test_long_names_accents_and_markup_preserved(self):
        item = dict(self.item, student_name='José Ángel & María <Prueba>', course_name='Programación avanzada ' * 20)
        extracted = self.text(render_pdf(item))
        self.assertIn(item['student_name'], extracted)
        self.assertIn('Programación avanzada', extracted)
        self.assertIn('Formación internacional', extracted)
        self.assertNotIn('Pendiente de revisión', extracted)
        with self.assertRaises(ValueError):
            render_pdf(dict(item, invalidated_at='2026-11-29'))
        with self.assertRaises(ValueError):
            render_pdf(dict(item, id=''))

    def test_revalidate_current_eligibility_even_with_existing_row(self):
        c = self.case
        # Un registro inconsistente no habilita una descarga por tener folio.
        with c.db:
            c.db.execute("UPDATE grades SET grade='0' WHERE group_id=? AND student_id='student'", (c.gid,))
        with self.assertRaises(ValueError):
            a.download_certificate(c.db, c.student, self.item['id'])

    def token(self):
        from app import auth
        c = self.case
        # Sustituir solo la cuenta sintética sin credenciales de esta base temporal.
        with c.db:
            c.db.execute("DELETE FROM users WHERE id='student'")
        auth.create_user(c.db, 'participante', 'Clave-local-2026', 'student', user_id='student')
        return auth.login(c.db, 'participante', 'Clave-local-2026')

    def test_deferred_download_rejects_invalidation_after_screen_prepared(self):
        from functools import partial
        c = self.case
        generate = partial(a.download_for_session, c.path, self.token(), self.item['id'])
        self.assertTrue(generate().startswith(b'%PDF-'))
        request = a.request_correction(c.db, c.teacher, c.gid, 'student', 'grade', 90, 'Corrección posterior')
        a.authorize_correction(c.db, c.coord, request)
        a.apply_correction(c.db, c.teacher, request)
        with self.assertRaisesRegex(ValueError, 'invalidada'):
            generate()

    def test_deferred_download_rejects_revoked_login(self):
        from app import auth
        c = self.case
        token = self.token()
        auth.logout(c.db, token)
        with self.assertRaises(PermissionError):
            a.download_for_session(c.path, token, self.item['id'])
