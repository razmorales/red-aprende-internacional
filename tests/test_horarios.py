
import unittest
from datetime import datetime, timezone

from app.horarios import convertir_horario
from app.horarios import obtener_horarios


class TestHorarios(unittest.TestCase):

    def setUp(self):
        self.fecha = datetime(2026, 11, 10, 18, 0)

    def test_mexico_colombia(self):
        resultado = convertir_horario(
            self.fecha, "México", "Colombia"
        )
        self.assertEqual(resultado.hour, 19)

    def test_mexico_espana(self):
        resultado = convertir_horario(
            self.fecha, "México", "España"
        )
        self.assertEqual(resultado.hour, 1)

    def test_cambio_de_fecha(self):
        resultado = convertir_horario(
            self.fecha, "México", "España"
        )
        self.assertEqual(resultado.day, 11)

    def test_misma_zona(self):
        resultado = convertir_horario(
            self.fecha, "México", "México"
        )
        self.assertEqual(resultado.hour, 18)

    def test_horario_verano_espana(self):
        fecha = datetime(2026, 7, 10, 18, 0)
        resultado = convertir_horario(
            fecha, "México", "España"
        )
        self.assertEqual(resultado.hour, 2)
        self.assertEqual(resultado.day, 11)

    def test_pais_origen_invalido(self):
        with self.assertRaises(ValueError):
            convertir_horario(
                self.fecha, "Argentina", "México"
            )

    def test_pais_destino_invalido(self):
        with self.assertRaises(ValueError):
            convertir_horario(
                self.fecha, "México", "Francia"
            )

    def test_tres_paises(self):
        resultado = obtener_horarios(
            self.fecha, "México"
        )
        self.assertEqual(len(resultado), 3)

    def test_mismo_instante(self):
        mexico = convertir_horario(
            self.fecha, "México", "México"
        )
        espana = convertir_horario(
            self.fecha, "México", "España"
        )
        self.assertEqual(
            mexico.astimezone(timezone.utc),
            espana.astimezone(timezone.utc)
        )

    def test_hora_inexistente(self):
        fecha = datetime(2026, 3, 29, 2, 30)

        with self.assertRaises(ValueError):
            convertir_horario(
                fecha, "España", "México"
            )

    def test_hora_ambigua(self):
        fecha = datetime(2026, 10, 25, 2, 30)

        with self.assertRaises(ValueError):
            convertir_horario(
                fecha, "España", "México"
            )


if __name__ == "__main__":
    unittest.main()
