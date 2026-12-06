import unittest

from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.juego.EvaluadorVictoria import EvaluadorVictoria
from src.modelo.tablero.ConstructorTablero import ConstructorTablero
from src.modelo.tablero.Coordenada import Coordenada
from tests.colocacion_fija import ColocacionFija


class PruebasEvaluadorVictoria(unittest.TestCase):

    def setUp(self):
        # Tablero de 3x3 con una sola mina en la esquina (0, 0)
        configuracion = ConfiguracionDificultad(filas=3, columnas=3, minas=1, nombre="mini")
        estrategia = ColocacionFija([Coordenada(0, 0)])
        self.tablero = ConstructorTablero(estrategia).construir(configuracion)
        self.evaluador = EvaluadorVictoria()

    def _descubrir_seguras(self, excepto=None):
        for coordenada in self.tablero.coordenadas():
            casilla = self.tablero.casilla(coordenada)
            if not casilla.tiene_mina and coordenada != excepto:
                casilla.descubrir()

    def test_tablero_nuevo_no_es_victoria(self):
        self.assertFalse(self.evaluador.hay_victoria(self.tablero))

    def test_todas_las_seguras_descubiertas_es_victoria(self):
        self._descubrir_seguras()
        self.assertTrue(self.evaluador.hay_victoria(self.tablero))

    def test_falta_una_segura_no_es_victoria(self):
        self._descubrir_seguras(excepto=Coordenada(2, 2))
        self.assertFalse(self.evaluador.hay_victoria(self.tablero))

    def test_bandera_en_segura_cubierta_no_cuenta(self):
        self._descubrir_seguras(excepto=Coordenada(2, 2))
        self.tablero.casilla(Coordenada(2, 2)).alternar_bandera()
        self.assertFalse(self.evaluador.hay_victoria(self.tablero))

    def test_ganar_sin_banderas_en_las_minas(self):
        # Las banderas no son necesarias para ganar
        self._descubrir_seguras()
        self.assertEqual(self.tablero.total_banderas, 0)
        self.assertTrue(self.evaluador.hay_victoria(self.tablero))


if __name__ == "__main__":
    unittest.main()
