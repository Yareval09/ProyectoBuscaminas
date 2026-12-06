import unittest

from src.modelo.colocacion.ColocacionMinas import ColocacionMinas
from src.modelo.eventos.Observador import Observador
from tests.colocacion_fija import ColocacionFija


class PruebasClasesAbstractas(unittest.TestCase):

    def test_observador_no_se_puede_crear_directamente(self):
        with self.assertRaises(TypeError):
            Observador()

    def test_observador_sin_actualizar_no_se_puede_crear(self):
        class Incompleto(Observador):
            pass
        with self.assertRaises(TypeError):
            Incompleto()

    def test_observador_que_implementa_actualizar_se_puede_crear(self):
        class Completo(Observador):
            def actualizar(self, evento):
                pass
        Completo()

    def test_colocacion_minas_no_se_puede_crear_directamente(self):
        with self.assertRaises(TypeError):
            ColocacionMinas()

    def test_estrategia_sin_colocar_minas_no_se_puede_crear(self):
        class Incompleta(ColocacionMinas):
            pass
        with self.assertRaises(TypeError):
            Incompleta()

    def test_colocacion_fija_es_una_estrategia_valida(self):
        # Strategy: se puede cambiar la forma de colocar minas sin tocar al constructor
        self.assertIsInstance(ColocacionFija([]), ColocacionMinas)


if __name__ == "__main__":
    unittest.main()
