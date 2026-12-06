import unittest

from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.tablero.CasillasVacias import CasillasVacias
from src.modelo.tablero.ConstructorTablero import ConstructorTablero
from src.modelo.tablero.Coordenada import Coordenada
from tests.colocacion_fija import ColocacionFija


def construir(filas, columnas, minas):
    """Tablero con minas en las posiciones (fila, columna) indicadas."""
    posiciones = [Coordenada(f, c) for f, c in minas]
    configuracion = ConfiguracionDificultad(filas=filas, columnas=columnas, minas=len(posiciones), nombre="prueba")
    return ConstructorTablero(ColocacionFija(posiciones)).construir(configuracion)


class PruebasCasillasVacias(unittest.TestCase):

    def setUp(self):
        self.expansion = CasillasVacias()

    def test_casilla_con_numero_solo_se_descubre_ella(self):
        t = construir(4, 4, [(0, 0)])
        descubiertas = self.expansion.expandir(t, Coordenada(0, 1))   # vecina de la mina: tiene numero
        self.assertEqual(descubiertas, [Coordenada(0, 1)])
        self.assertEqual(t.total_descubiertas, 1)

    def test_casilla_vacia_se_expande_por_todo_el_tablero(self):
        t = construir(4, 4, [(0, 0)])
        descubiertas = self.expansion.expandir(t, Coordenada(3, 3))   # esquina lejana: vacia
        self.assertEqual(descubiertas[0], Coordenada(3, 3))           # la primera es el origen
        self.assertEqual(len(descubiertas), 15)                       # todas menos la mina
        self.assertEqual(len(set(descubiertas)), 15)                  # sin repetidas
        self.assertFalse(t.casilla(Coordenada(0, 0)).esta_descubierta)

    def test_nunca_descubre_una_mina(self):
        t = construir(5, 5, [(2, 2)])
        self.expansion.expandir(t, Coordenada(0, 0))
        self.assertFalse(t.casilla(Coordenada(2, 2)).esta_descubierta)
        self.assertEqual(t.total_descubiertas, 24)

    def test_la_expansion_llega_a_bordes_y_esquinas_sin_error(self):
        t = construir(5, 5, [(2, 2)])
        self.expansion.expandir(t, Coordenada(0, 0))
        for esquina in (Coordenada(0, 4), Coordenada(4, 0), Coordenada(4, 4)):
            self.assertTrue(t.casilla(esquina).esta_descubierta)

    def test_se_detiene_en_los_numeros(self):
        # Muro de minas en la columna 2: la expansion desde la izquierda no lo atraviesa
        t = construir(3, 5, [(0, 2), (1, 2), (2, 2)])
        descubiertas = self.expansion.expandir(t, Coordenada(1, 0))
        self.assertEqual(len(descubiertas), 6)                         # columnas 0 y 1
        for c in t.coordenadas():
            if c.columna >= 2:
                self.assertFalse(t.casilla(c).esta_descubierta)

    def test_no_descubre_casillas_con_bandera(self):
        t = construir(4, 4, [(0, 0)])
        t.casilla(Coordenada(3, 0)).alternar_bandera()
        self.expansion.expandir(t, Coordenada(3, 3))
        self.assertTrue(t.casilla(Coordenada(3, 0)).tiene_bandera)
        self.assertFalse(t.casilla(Coordenada(3, 0)).esta_descubierta)
        self.assertEqual(t.total_descubiertas, 14)

    def test_origen_con_bandera_no_cambia_nada(self):
        t = construir(4, 4, [(0, 0)])
        t.casilla(Coordenada(3, 3)).alternar_bandera()
        self.assertEqual(self.expansion.expandir(t, Coordenada(3, 3)), [])
        self.assertEqual(t.total_descubiertas, 0)
        self.assertTrue(t.casilla(Coordenada(3, 3)).tiene_bandera)

    def test_origen_ya_descubierto_no_cambia_nada(self):
        t = construir(4, 4, [(0, 0)])
        self.expansion.expandir(t, Coordenada(0, 1))
        self.assertEqual(self.expansion.expandir(t, Coordenada(0, 1)), [])
        self.assertEqual(t.total_descubiertas, 1)

    def test_origen_fuera_del_tablero_lanza_error(self):
        t = construir(4, 4, [(0, 0)])
        with self.assertRaises(IndexError):
            self.expansion.expandir(t, Coordenada(9, 9))


if __name__ == "__main__":
    unittest.main()
