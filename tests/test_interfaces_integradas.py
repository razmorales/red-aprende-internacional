"""Recorrido de pantallas con módulos reales y bases temporales de laboratorio."""
import importlib.util
from datetime import date
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from app import recorrido, sesiones


@unittest.skipUnless(importlib.util.find_spec('streamlit'),
                     'Instalar requirements.txt para ejecutar las pantallas')
class InterfacesIntegradasTests(unittest.TestCase):
    def test_inscripcion_pago_sesion_cancelacion_y_reprogramacion(self):
        from streamlit.testing.v1 import AppTest
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(recorrido, 'DB', str(Path(tmp) / 'recorrido.sqlite3')), \
                patch.object(sesiones, 'BASE_DATOS', str(Path(tmp) / 'sesiones.sqlite3')):
            at = AppTest.from_file(
                str(Path(__file__).resolve().parents[1] / 'interfaz.py'),
                default_timeout=20).run()

            def comprobar():
                self.assertEqual(list(at.exception), [])

            def pagina(nombre):
                at.sidebar.radio[0].set_value(nombre).run()
                comprobar()

            def boton(nombre):
                return next(item for item in at.button if item.label == nombre)

            def texto():
                return '\n'.join(item.value for item in at.markdown)

            comprobar()
            pagina('Cursos')
            boton('Preparar datos ficticios').click().run()
            comprobar()
            pagina('Grupos')
            boton('Solicitar inscripción').click().run()
            comprobar()
            pagina('Inscripciones')
            boton('Simular aprobación').click().run()
            comprobar()
            self.assertIn('Confirmada', texto())
            self.assertIn('350.00 MXN', texto())
            pagina('Sesiones vinculadas')
            at.sidebar.selectbox[0].set_value('Administración México demo').run()
            at.text_input[0].set_value('Sesión de integración')
            at.text_input[1].set_value('https://example.org/sesion')
            boton('Registrar sesión vinculada').click().run()
            comprobar()
            at.sidebar.selectbox[0].set_value('Estudiante demo').run()
            for pais, esperado in [('México', '30/11/2026 18:00'),
                                    ('Colombia', '30/11/2026 19:00'),
                                    ('España', '01/12/2026 01:00')]:
                next(x for x in at.selectbox if x.label == 'Zona del usuario').set_value(pais).run()
                comprobar()
                self.assertIn(esperado, texto())
                self.assertEqual(len(at.get('link_button')), 1)
            at.sidebar.selectbox[0].set_value('Administración México demo').run()
            boton('Cancelar sesión vinculada').click().run()
            comprobar()
            at.sidebar.selectbox[0].set_value('Estudiante demo').run()
            self.assertIn('CANCELADA', texto())
            self.assertEqual(len(at.get('link_button')), 0)
            at.sidebar.selectbox[0].set_value('Administración México demo').run()
            next(x for x in at.date_input if x.label == 'Nueva fecha').set_value(date(2026, 12, 1))
            boton('Reprogramar sesión vinculada').click().run()
            comprobar()
            items = sesiones.consultar_sesiones()
            self.assertEqual(len(items), 2)
            original = next(x for x in items if x['estado'] == 'CANCELADA')
            nueva = next(x for x in items if x['estado'] == 'PROGRAMADA')
            self.assertEqual(nueva['sesion_original_id'], original['id'])
            self.assertEqual(nueva['grupo_id'], original['grupo_id'])
            at.sidebar.selectbox[0].set_value('Estudiante demo').run()
            self.assertEqual(len(at.get('link_button')), 1)
            pagina('Sesiones')
            pagina('Académico')
            pagina('Constancias')
            self.assertTrue(boton('Emitir constancia').disabled)
