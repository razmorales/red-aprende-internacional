"""Flujo de pantallas con autenticación real local y bases temporales."""
from datetime import date
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from app import academics, auth, recorrido
from examples.setup_arteaga import seed


class InterfacesIntegradasTests(unittest.TestCase):
    def test_inscripcion_pago_sesion_cancelacion_y_reprogramacion(self):
        from streamlit.testing.v1 import AppTest
        with tempfile.TemporaryDirectory() as tmp, patch.object(recorrido, 'DB', str(Path(tmp) / 'recorrido.sqlite3')):
            with academics.connect(recorrido.DB) as db:
                seed(db, 'Prueba-local-2026')
            at = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'interfaz.py'), default_timeout=20).run()

            def comprobar():
                self.assertEqual(list(at.exception), [])

            def boton(nombre):
                return next(item for item in at.button if item.label == nombre)

            def login(username):
                if any(b.label == 'Cerrar sesión' for b in at.button):
                    boton('Cerrar sesión').click().run()
                next(x for x in at.text_input if x.label == 'Usuario').set_value(username)
                next(x for x in at.text_input if x.label == 'Contraseña').set_value('Prueba-local-2026')
                boton('Entrar').click().run()
                comprobar()

            def pagina(nombre):
                at.sidebar.radio[0].set_value(nombre).run()
                comprobar()

            def texto():
                return '\n'.join(item.value for item in at.markdown)

            self.assertEqual(len(at.sidebar.radio), 0)
            login('estudiante_a')
            pagina('Grupos')
            # El grupo de México se elige por su etiqueta, independientemente del orden.
            with academics.connect(recorrido.DB) as db:
                gid = db.execute("SELECT id FROM groups WHERE country='MX'").fetchone()[0]
            boton_key = next(x for x in at.button if x.key == 'reserve'+gid)
            boton_key.click().run()
            pagina('Inscripciones')
            boton('Simular aprobación').click().run()
            comprobar()
            self.assertIn('Confirmada', texto())
            self.assertIn('350.00 MXN', texto())
            login('administracion_mx')
            pagina('Sesiones vinculadas')
            next(x for x in at.text_input if x.label == 'Nombre de sesión').set_value('Sesión de integración')
            next(x for x in at.text_input if x.label == 'Enlace HTTPS').set_value('https://example.org/sesion')
            boton('Registrar sesión vinculada').click().run()
            comprobar()
            login('estudiante_a')
            pagina('Sesiones vinculadas')
            for pais, esperado in [('México','30/11/2026 18:00'), ('Colombia','30/11/2026 19:00'), ('España','01/12/2026 01:00')]:
                next(x for x in at.selectbox if x.label == 'Zona del usuario').set_value(pais).run()
                comprobar()
                self.assertIn(esperado, texto())
                self.assertEqual(len(at.get('link_button')), 1)
            login('administracion_mx')
            pagina('Sesiones vinculadas')
            boton('Cancelar sesión vinculada').click().run()
            comprobar()
            login('estudiante_a')
            pagina('Sesiones vinculadas')
            self.assertIn('CANCELADA', texto())
            self.assertEqual(len(at.get('link_button')), 0)
            login('administracion_mx')
            pagina('Sesiones vinculadas')
            next(x for x in at.date_input if x.label == 'Nueva fecha').set_value(date(2026,12,1))
            boton('Reprogramar sesión vinculada').click().run()
            comprobar()
            with academics.connect(recorrido.DB) as db:
                items = [dict(r) for r in db.execute('SELECT * FROM sesiones')]
            self.assertEqual(len(items), 2)
            original = next(x for x in items if x['estado'] == 'CANCELADA')
            nueva = next(x for x in items if x['estado'] == 'PROGRAMADA')
            self.assertEqual(nueva['sesion_original_id'], original['id'])
            self.assertEqual(nueva['grupo_id'], original['grupo_id'])
            login('estudiante_a')
            pagina('Académico')
            self.assertIn('Asistencia no calculable', texto())
            pagina('Constancias')
            self.assertFalse(any(b.label == 'Emitir constancia' for b in at.button))

    def test_academic_screens_emit_reject_and_correct_after_closure(self):
        from streamlit.testing.v1 import AppTest
        from test_academics import AcademicTests
        fixture = AcademicTests('test_two_students_and_idempotent_certificate')
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        fixture.complete(fixture.sessions())
        for username, identifier, role, country, site in [
                ('admin','admin','site_admin','MX','CDMX'),
                ('docente','teacher','teacher','ES',None),
                ('coord','coordinator','country_coordinator','MX',None)]:
            auth.create_user(fixture.db, username, 'Prueba-local-2026', role, country, site, user_id=identifier)
        with patch.object(recorrido, 'DB', fixture.path):
            at = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'interfaz.py'), default_timeout=20).run()
            def button(label):
                return next(item for item in at.button if item.label == label)
            def login(username):
                if any(b.label == 'Cerrar sesión' for b in at.button):
                    button('Cerrar sesión').click().run()
                next(x for x in at.text_input if x.label == 'Usuario').set_value(username)
                next(x for x in at.text_input if x.label == 'Contraseña').set_value('Prueba-local-2026')
                button('Entrar').click().run()
                self.assertEqual(list(at.exception), [])
            def page(name):
                at.sidebar.radio[0].set_value(name).run()
                self.assertEqual(list(at.exception), [])
            login('coord')
            page('Académico')
            button('Cerrar académicamente').click().run()
            self.assertTrue(academics.closed(fixture.db, fixture.gid))
            login('admin')
            page('Constancias')
            button('Emitir constancia').click().run()
            self.assertEqual(list(at.exception), [])
            self.assertEqual(len(at.get('download_button')), 1)
            next(x for x in at.selectbox if x.label == 'Estudiante').set_value('student-b').run()
            button('Emitir constancia').click().run()
            self.assertIn('Asistencia inferior al mínimo', at.error[0].value)
            login('docente')
            page('Académico')
            next(x for x in at.selectbox if x.label == 'Estudiante').set_value('student').run()
            next(x for x in at.number_input if x.label == 'Calificación final').set_value(60.0)
            next(x for x in at.text_input if x.label == 'Motivo de corrección o solicitud').set_value('Acta corregida')
            button('Guardar calificación').click().run()
            self.assertEqual(list(at.exception), [])
            login('coord')
            page('Académico')
            button('Autorizar').click().run()
            login('docente')
            page('Académico')
            button('Aplicar cambio autorizado').click().run()
            self.assertEqual(list(at.exception), [])
            self.assertIsNone(academics.result(fixture.db, fixture.student, fixture.gid, 'student')['certificate'])
            self.assertTrue(academics.closed(fixture.db, fixture.gid))
