"""Consulta y registro de habilitación desde las pantallas autenticadas."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from app import academics, courses, user_directory, recorrido
from examples.setup_arteaga import seed


class DirectoryUITests(unittest.TestCase):
    def test_coordinator_replaces_revoked_teacher_from_group_screen(self):
        from streamlit.testing.v1 import AppTest
        from app import auth, groups, teacher_courses
        with tempfile.TemporaryDirectory() as tmp, patch.object(recorrido, 'DB', str(Path(tmp)/'replacement.sqlite3')):
            with academics.connect(recorrido.DB) as db:
                seed(db, 'Prueba-local-2026')
                group = db.execute("SELECT * FROM groups WHERE country='MX'").fetchone()
                gid, cid = group['id'], group['course_id']
                auth.create_user(db, 'docente_sustituto', 'Prueba-local-2026', 'teacher', user_id='ui-substitute')
                teacher_courses.set_enabled(db, cid, 'ui-substitute', True, 'demo-director-ja')
                teacher_courses.set_enabled(db, cid, group['teacher_id'], False, 'demo-director-ja')
            app = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'interfaz.py'), default_timeout=20).run()
            next(x for x in app.text_input if x.label=='Usuario').set_value('coordinacion_mx')
            next(x for x in app.text_input if x.label=='Contraseña').set_value('Prueba-local-2026')
            next(x for x in app.button if x.label=='Entrar').click().run()
            app.sidebar.radio[0].set_value('Grupos').run()
            next(x for x in app.selectbox if x.label=='Docente sustituto habilitado').set_value('ui-substitute')
            next(x for x in app.text_input if x.label=='Motivo del relevo').set_value('Revocación por Dirección')
            next(x for x in app.button if x.label=='Asignar sustituto').click().run()
            self.assertEqual(list(app.exception), [])
            with academics.connect(recorrido.DB) as db:
                self.assertEqual(groups.load(db, gid)['teacher_id'], 'ui-substitute')
                self.assertEqual(db.execute("SELECT COUNT(*) FROM academic_events WHERE group_id=? AND action='teacher_replaced'", (gid,)).fetchone()[0], 1)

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

    def test_group_screen_uses_shared_registry_and_student_account_for_reservation(self):
        from streamlit.testing.v1 import AppTest
        with tempfile.TemporaryDirectory() as tmp, patch.object(recorrido,'DB',str(Path(tmp)/'groups-ui.sqlite3')):
            with academics.connect(recorrido.DB) as db:
                seed(db,'Prueba-local-2026')
            app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'interfaz.py'),default_timeout=20).run()
            def button(label):
                return next(x for x in app.button if x.label==label)
            def login(username):
                if any(x.label=='Cerrar sesión' for x in app.button): button('Cerrar sesión').click().run()
                next(x for x in app.text_input if x.label=='Usuario').set_value(username)
                next(x for x in app.text_input if x.label=='Contraseña').set_value('Prueba-local-2026')
                button('Entrar').click().run()
                self.assertEqual(list(app.exception),[])
            def groups_page():
                app.sidebar.radio[0].set_value('Grupos').run()
                self.assertEqual(list(app.exception),[])
            login('coordinacion_mx')
            groups_page()
            next(x for x in app.text_input if x.label=='Nombre del grupo').set_value('Grupo conectado')
            next(x for x in app.selectbox if x.label=='Docente habilitado').set_value('demo-teacher-ja')
            button('Crear grupo en borrador').click().run()
            self.assertEqual(list(app.exception),[])
            with academics.connect(recorrido.DB) as db:
                group=db.execute("SELECT * FROM groups WHERE name='Grupo conectado'").fetchone()
                gid=group['id']
                self.assertEqual(group['status'],'draft')
                self.assertTrue(user_directory.teacher_is_enabled(db,group['course_id'],group['teacher_id']))
            login('direccion')
            groups_page()
            next(x for x in app.text_input if x.label=='Precio ficticio (MXN)').set_value('480.00')
            button('Fijar precio').click().run()
            login('coordinacion_mx')
            groups_page()
            next(x for x in app.checkbox if x.label=='Confirmo apertura y bloqueo de criterios académicos').check()
            button('Abrir inscripciones').click().run()
            self.assertEqual(list(app.exception),[])
            login('estudiante_a')
            groups_page()
            next(x for x in app.button if x.key=='reserve'+gid).click().run()
            self.assertEqual(list(app.exception),[])
            with academics.connect(recorrido.DB) as db:
                row=db.execute("SELECT * FROM enrollments WHERE group_id=?",(gid,)).fetchone()
                self.assertEqual(row['student_id'],'demo-student-ja')
                self.assertEqual(row['status'],'reserved')
