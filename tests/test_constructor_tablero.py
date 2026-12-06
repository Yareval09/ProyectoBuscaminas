import unittest

from src.modelo.colocacion.ColocacionAleatoria import ColocacionAleatoria
from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.tablero.ConstructorTablero import ConstructorTablero
from src.modelo.tablero.Coordenada import Coordenada
from src.modelo.tablero.Tablero import Tablero
from tests.colocacion_fija import ColocacionFija


class PruebasConstructorTablero(unittest.TestCase):

    def _construir(self, minas):
        """Tablero de 3x3 con minas en las coordenadas (fila, columna) dadas."""
        posiciones = [Coordenada(f, c) for f, c in minas]
        configuracion = ConfiguracionDificultad(
            filas=3, columnas=3, minas=len(posiciones), nombre="mini"
        )
        return ConstructorTablero(ColocacionFija(posiciones)).construir(configuracion)

    def _vecinas(self, tablero, fila, columna):
        return tablero.casilla(Coordenada(fila, columna)).minas_vecinas

    def test_mina_en_esquina(self):
        t = self._construir([(0, 0)])
        self.assertEqual(self._vecinas(t, 0, 1), 1)
        self.assertEqual(self._vecinas(t, 1, 0), 1)
        self.assertEqual(self._vecinas(t, 1, 1), 1)
        self.assertEqual(self._vecinas(t, 0, 2), 0)
        self.assertEqual(self._vecinas(t, 2, 2), 0)

    def test_mina_en_borde(self):
        t = self._construir([(0, 1)])
        for fila, columna in [(0, 0), (0, 2), (1, 0), (1, 1), (1, 2)]:
            self.assertEqual(self._vecinas(t, fila, columna), 1)
        for columna in range(3):
            self.assertEqual(self._vecinas(t, 2, columna), 0)

    def test_mina_en_el_centro(self):
        t = self._construir([(1, 1)])
        for coordenada in t.coordenadas():
            if coordenada != Coordenada(1, 1):
                self.assertEqual(self._vecinas(t, coordenada.fila, coordenada.columna), 1)

    def test_dos_minas_suman_en_sus_vecinas(self):
        t = self._construir([(0, 0), (0, 2)])
        self.assertEqual(self._vecinas(t, 0, 1), 2)
        self.assertEqual(self._vecinas(t, 1, 1), 2)
        self.assertEqual(self._vecinas(t, 1, 0), 1)

    def test_todas_las_casillas_quedan_cubiertas(self):
        t = self._construir([(0, 0)])
        self.assertEqual(t.total_descubiertas, 0)

    def test_dimensiones_y_minas_del_nivel_dificil(self):
        configuracion = ConfiguracionDificultad(filas=16, columnas=30, minas=99, nombre="Dificil")
        t = ConstructorTablero(ColocacionAleatoria()).construir(configuracion)
        self.assertEqual((t.filas, t.columnas, t.total_minas), (16, 30, 99))

    def test_excluidas_quedan_sin_mina_y_el_numero_se_calcula_igual(self):
        # Zona segura alrededor de (4, 4): la casilla central no puede tener mina ni minas vecinas
        zona = {Coordenada(4, 4), *Tablero(9, 9).vecinas(Coordenada(4, 4))}
        configuracion = ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre="Facil")
        for _ in range(50):
            t = ConstructorTablero(ColocacionAleatoria()).construir(configuracion, zona)
            self.assertEqual(t.total_minas, 10)
            self.assertEqual(self._vecinas(t, 4, 4), 0)
            self.assertFalse(t.casilla(Coordenada(4, 4)).tiene_mina)


if __name__ == "__main__":
    unittest.main()
