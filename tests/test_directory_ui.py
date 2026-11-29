"""Consulta y registro de habilitación desde las pantallas autenticadas."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from app import academics, courses, user_directory, recorrido
from examples.setup_arteaga import seed


class DirectoryUITests(unittest.TestCase):
    def test_director_enables_course_teacher_then_coordinator_reads_registry(self):
        from streamlit.testing.v1 import AppTest
        with tempfile.TemporaryDirectory() as tmp, patch.object(recorrido,'DB',str(Path(tmp)/'ui.sqlite3')):
            with academics.connect(recorrido.DB) as db:
                seed(db,'Prueba-local-2026')
                director = dict(id='demo-director-ja',role='international_director',active=True)
                course = courses.create(db,director,dict(name='Curso sin habilitados',description='Prueba',objectives='Probar',attendance_min=80,grade_min=70))
                courses.publish(db, director, course['id'])
                self.assertFalse(user_directory.teacher_is_enabled(db,course['id'],'demo-teacher-ja'))
            app = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'interfaz.py'),default_timeout=20).run()
            def button(label):
                return next(x for x in app.button if x.label==label)
            def login(username):
                if any(x.label=='Cerrar sesión' for x in app.button): button('Cerrar sesión').click().run()
                next(x for x in app.text_input if x.label=='Usuario').set_value(username)
                next(x for x in app.text_input if x.label=='Contraseña').set_value('Prueba-local-2026')
                button('Entrar').click().run()
                self.assertEqual(list(app.exception),[])
            def directory():
                app.sidebar.radio[0].set_value('Usuarios y habilitaciones').run()
                self.assertEqual(list(app.exception),[])
            login('direccion')
            directory()
            next(x for x in app.selectbox if x.label=='Curso para consultar habilitaciones').set_value(course['id']).run()
            next(x for x in app.checkbox if x.label=='Habilitado para impartir el curso').check()
            button('Guardar habilitación').click().run()
            self.assertEqual(list(app.exception),[])
            with academics.connect(recorrido.DB) as db:
                self.assertTrue(user_directory.teacher_is_enabled(db,course['id'],'demo-teacher-ja'))
            login('coordinacion_mx')
            directory()
            next(x for x in app.selectbox if x.label=='Curso para consultar habilitaciones').set_value(course['id']).run()
            self.assertEqual(list(app.exception),[])
            self.assertTrue(any('docente' in str(x.value) for x in app.dataframe))
            self.assertFalse(any(x.label=='Guardar habilitación' for x in app.button))
