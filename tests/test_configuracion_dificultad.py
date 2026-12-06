import unittest
from dataclasses import FrozenInstanceError

from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad


class PruebasConfiguracionDificultad(unittest.TestCase):

    def test_configuracion_valida(self):
        c = ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre="Facil")
        self.assertEqual((c.filas, c.columnas, c.minas, c.nombre), (9, 9, 10, "Facil"))

    def test_maximo_de_minas_permitido(self):
        # 80 minas en 81 casillas: lo máximo que se permite
        c = ConfiguracionDificultad(filas=9, columnas=9, minas=80, nombre="Extremo")
        self.assertEqual(c.minas, 80)

    def test_filas_cero_lanza_error(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(filas=0, columnas=9, minas=10, nombre="x")

    def test_columnas_cero_lanza_error(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(filas=9, columnas=0, minas=10, nombre="x")

    def test_minas_cero_lanza_error(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(filas=9, columnas=9, minas=0, nombre="x")

    def test_minas_igual_a_casillas_lanza_error(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(filas=9, columnas=9, minas=81, nombre="x")

    def test_minas_mayor_a_casillas_lanza_error(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(filas=9, columnas=9, minas=100, nombre="x")

    def test_nombre_vacio_lanza_error(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre="   ")

    def test_nombre_no_texto_lanza_error(self):
        with self.assertRaises(TypeError):
            ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre=5)

    def test_filas_no_entero_lanza_error(self):
        with self.assertRaises(TypeError):
            ConfiguracionDificultad(filas="9", columnas=9, minas=10, nombre="x")

    def test_booleano_no_cuenta_como_entero(self):
        with self.assertRaises(TypeError):
            ConfiguracionDificultad(filas=True, columnas=9, minas=10, nombre="x")

    def test_es_inmutable(self):
        c = ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre="Facil")
        with self.assertRaises(FrozenInstanceError):
            c.filas = 5


if __name__ == "__main__":
    unittest.main()
