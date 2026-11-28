
import unittest
import tempfile

from pathlib import Path
from datetime import datetime
from unittest.mock import patch

from app import sesiones


class TestSesiones(unittest.TestCase):

    def setUp(self):

        self.temporal = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporal.cleanup)

        ruta = Path(self.temporal.name) / "pruebas.sqlite3"

        parche = patch.object(
            sesiones, "BASE_DATOS", str(ruta)
        )

        parche.start()
        self.addCleanup(parche.stop)

        sesiones.actualizar_estructura()

        self.fecha = datetime(2026, 11, 10, 18, 0)
        self.nueva_fecha = datetime(2026, 11, 12, 18, 0)
        self.enlace = "https://example.com/"

    def crear_sesion(self):

        return sesiones.registrar_sesion(
            "GRP-MX-01",
            "Introduccion a Python",
            "México",
            self.fecha,
            self.enlace
        )

    def test_registrar_sesion(self):

        identificador = self.crear_sesion()
        registros = sesiones.consultar_sesiones()

        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0]["id"], identificador)
        self.assertEqual(registros[0]["estado"], "PROGRAMADA")

    def test_persistencia(self):

        identificador = self.crear_sesion()

        sesiones.actualizar_estructura()

        registros = sesiones.consultar_sesiones()

        self.assertEqual(registros[0]["id"], identificador)

    def test_enlace_vacio(self):

        with self.assertRaises(ValueError):

            sesiones.registrar_sesion(
                "GRP-MX-01",
                "Sesion de prueba",
                "México",
                self.fecha,
                ""
            )

        self.assertEqual(sesiones.consultar_sesiones(), [])

    def test_enlace_http_invalido(self):

        with self.assertRaises(ValueError):

            sesiones.registrar_sesion(
                "GRP-MX-01",
                "Sesion de prueba",
                "México",
                self.fecha,
                "http://example.com/"
            )

    def test_cancelar_sesion(self):

        identificador = self.crear_sesion()

        self.assertTrue(
            sesiones.cancelar_sesion(identificador)
        )

        registros = sesiones.consultar_sesiones()

        self.assertEqual(registros[0]["estado"], "CANCELADA")

    def test_cancelacion_repetida(self):

        identificador = self.crear_sesion()

        sesiones.cancelar_sesion(identificador)

        self.assertFalse(
            sesiones.cancelar_sesion(identificador)
        )

    def test_cancelar_sesion_inexistente(self):

        self.assertFalse(
            sesiones.cancelar_sesion("ID-INEXISTENTE")
        )

    def test_reprogramar_sesion(self):

        original = self.crear_sesion()

        sesiones.cancelar_sesion(original)

        nuevo = sesiones.reprogramar_sesion(
            original,
            self.nueva_fecha,
            self.enlace
        )

        registros = {
            s["id"]: s
            for s in sesiones.consultar_sesiones()
        }

        self.assertEqual(len(registros), 2)
        self.assertEqual(registros[original]["estado"], "CANCELADA")
        self.assertEqual(registros[nuevo]["estado"], "PROGRAMADA")
        self.assertEqual(registros[nuevo]["sesion_original_id"], original)

    def test_reprogramacion_duplicada(self):

        original = self.crear_sesion()

        sesiones.cancelar_sesion(original)

        sesiones.reprogramar_sesion(
            original,
            self.nueva_fecha,
            self.enlace
        )

        with self.assertRaises(ValueError):

            sesiones.reprogramar_sesion(
                original,
                datetime(2026, 11, 14, 18, 0),
                self.enlace
            )

        self.assertEqual(
            len(sesiones.consultar_sesiones()), 2
        )

    def test_reprogramar_sin_cancelar(self):

        original = self.crear_sesion()

        with self.assertRaises(ValueError):

            sesiones.reprogramar_sesion(
                original,
                self.nueva_fecha,
                self.enlace
            )

    def test_reprogramar_misma_fecha(self):

        original = self.crear_sesion()

        sesiones.cancelar_sesion(original)

        with self.assertRaises(ValueError):

            sesiones.reprogramar_sesion(
                original,
                self.fecha,
                self.enlace
            )


if __name__ == "__main__":
    unittest.main()
