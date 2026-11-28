import unittest
from app.schedules import (ScheduleError, cancel_session, create_session,
                           reschedule_session, session_view)

URL = 'https://example.org/sesion-de-prueba'


def example():
    return create_session('S01', 'GRP-MX-01', '2026-11-10T18:00',
                          'America/Mexico_City', URL)


class InternationalScheduleTests(unittest.TestCase):
    def test_mismo_instante_mexico_bogota_madrid(self):
        session = example()
        a = session_view(session, 'America/Mexico_City')
        b = session_view(session, 'America/Bogota')
        c = session_view(session, 'Europe/Madrid')
        self.assertEqual((a['viewer']['date'], a['viewer']['time']), ('2026-11-10', '18:00'))
        self.assertEqual((b['viewer']['date'], b['viewer']['time']), ('2026-11-10', '19:00'))
        self.assertEqual((c['viewer']['date'], c['viewer']['time']), ('2026-11-11', '01:00'))
        self.assertEqual(a['starts_at_utc'], b['starts_at_utc'])
        self.assertEqual(b['starts_at_utc'], c['starts_at_utc'])

    def test_madrid_cambia_en_primavera(self):
        s = create_session('S2', 'G', '2026-07-10T18:00', 'America/Mexico_City', URL)
        r = session_view(s, 'Europe/Madrid')
        self.assertEqual((r['viewer']['date'], r['viewer']['time']), ('2026-07-11', '02:00'))

    def test_otro_grupo_madrid_convierte_mexico(self):
        s = create_session('S3', 'G', '2026-12-10T10:00', 'Europe/Madrid', URL)
        self.assertEqual(session_view(s, 'America/Mexico_City')['viewer']['time'], '03:00')

    def test_hora_madrid_inexistente_en_dst(self):
        with self.assertRaisesRegex(ScheduleError, 'inexistente'):
            create_session('S4', 'G', '2026-03-29T02:30', 'Europe/Madrid', URL)

    def test_hora_madrid_ambigua_en_dst(self):
        with self.assertRaisesRegex(ScheduleError, 'ambigua'):
            create_session('S4', 'G', '2026-10-25T02:30', 'Europe/Madrid', URL)

    def test_rechaza_zona_inexistente(self):
        with self.assertRaises(ScheduleError):
            create_session('S4', 'G', '2026-11-10T18:00', 'Fake/Zone', URL)

    def test_rechaza_url_insegura(self):
        for url in ('javascript:alert(1)', 'http://example.org',
                    'https://user:password@example.org'):
            with self.subTest(url=url), self.assertRaises(ScheduleError):
                create_session('S4', 'G', '2026-11-10T18:00', 'America/Mexico_City', url)

    def test_enlace_requiere_autorizacion_de_servidor(self):
        s = example()
        self.assertIsNone(session_view(s, 'America/Bogota')['meeting_url'])
        self.assertEqual(session_view(s, 'America/Bogota', may_view_link=True)['meeting_url'], URL)

    def test_sesion_cancelada_oculta_enlace(self):
        s = cancel_session(example(), reason='Cierre institucional')
        v = session_view(s, 'Europe/Madrid', may_view_link=True)
        self.assertIsNone(v['meeting_url'])
        self.assertEqual(v['status'], 'cancelled')
        self.assertIn('No contabilizar', v['attendance_instruction'])

    def test_reprogramada_conserva_referencia(self):
        original, new = reschedule_session(example(), new_id='S01-R',
                                           new_start_local='2026-11-12T18:00')
        self.assertEqual(original['status'], 'rescheduled')
        self.assertEqual(new['replaces_session_id'], 'S01')
        self.assertEqual(new['status'], 'scheduled')

    def test_reprogramada_sin_doble_id(self):
        with self.assertRaises(ScheduleError):
            reschedule_session(example(), new_id='S01', new_start_local='2026-11-12T18:00')

    def test_rechaza_duracion_y_hora_con_offset(self):
        with self.assertRaises(ScheduleError):
            create_session('S', 'G', '2026-11-10T18:00', 'America/Mexico_City', URL, 0)
        with self.assertRaises(ScheduleError):
            create_session('S', 'G', '2026-11-10T18:00-06:00', 'America/Mexico_City', URL)


if __name__ == '__main__':
    unittest.main()
