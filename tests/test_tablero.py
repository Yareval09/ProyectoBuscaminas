import unittest

from src.modelo.tablero.Coordenada import Coordenada
from src.modelo.tablero.Tablero import Tablero


class PruebasTablero(unittest.TestCase):

    def test_dimensiones(self):
        t = Tablero(3, 5)
        self.assertEqual((t.filas, t.columnas, t.total_casillas), (3, 5, 15))

    def test_dimensiones_invalidas(self):
        with self.assertRaises(ValueError):
            Tablero(0, 3)
        with self.assertRaises(ValueError):
            Tablero(3, 0)
        with self.assertRaises(TypeError):
            Tablero("3", 3)
        with self.assertRaises(TypeError):
            Tablero(True, 3)

    def test_nace_cubierto_y_sin_minas(self):
        t = Tablero(4, 4)
        self.assertEqual((t.total_minas, t.total_banderas, t.total_descubiertas), (0, 0, 0))
        self.assertTrue(all(c.esta_cubierta for c in t.casillas()))

    def test_contiene(self):
        t = Tablero(3, 5)
        self.assertTrue(t.contiene(Coordenada(0, 0)))
        self.assertTrue(t.contiene(Coordenada(2, 4)))
        self.assertFalse(t.contiene(Coordenada(3, 0)))
        self.assertFalse(t.contiene(Coordenada(0, 5)))

    def test_casilla_devuelve_siempre_la_misma_y_son_distintas(self):
        t = Tablero(3, 3)
        self.assertIs(t.casilla(Coordenada(1, 1)), t.casilla(Coordenada(1, 1)))
        t.casilla(Coordenada(0, 0)).colocar_mina()
        self.assertFalse(t.casilla(Coordenada(0, 1)).tiene_mina)

    def test_casilla_fuera_lanza_error(self):
        t = Tablero(3, 3)
        with self.assertRaises(IndexError):
            t.casilla(Coordenada(3, 0))
        with self.assertRaises(IndexError):
            t.casilla(Coordenada(0, 3))

    def test_coordenadas_recorre_todo_fila_por_fila(self):
        t = Tablero(2, 3)
        self.assertEqual(
            list(t.coordenadas()),
            [Coordenada(0, 0), Coordenada(0, 1), Coordenada(0, 2),
             Coordenada(1, 0), Coordenada(1, 1), Coordenada(1, 2)],
        )

    def test_casillas_recorre_todas(self):
        self.assertEqual(len(list(Tablero(4, 5).casillas())), 20)

    def test_vecinas_centro_borde_y_esquinas(self):
        t = Tablero(3, 3)
        self.assertEqual(len(t.vecinas(Coordenada(1, 1))), 8)   # centro
        self.assertEqual(len(t.vecinas(Coordenada(0, 1))), 5)   # borde
        self.assertEqual(len(t.vecinas(Coordenada(0, 0))), 3)   # esquina superior izquierda
        self.assertEqual(len(t.vecinas(Coordenada(2, 2))), 3)   # esquina inferior derecha
        self.assertEqual(len(t.vecinas(Coordenada(2, 0))), 3)

    def test_vecinas_filtra_el_limite_superior(self):
        t = Tablero(3, 3)
        self.assertTrue(all(t.contiene(c) for c in t.vecinas(Coordenada(2, 2))))

    def test_tablero_de_una_casilla_no_tiene_vecinas(self):
        self.assertEqual(Tablero(1, 1).vecinas(Coordenada(0, 0)), [])

    def test_casillas_vecinas_coincide_con_vecinas(self):
        t = Tablero(3, 3)
        centro = Coordenada(1, 1)
        esperadas = [t.casilla(c) for c in t.vecinas(centro)]
        self.assertEqual(t.casillas_vecinas(centro), esperadas)

    def test_totales(self):
        t = Tablero(3, 3)
        t.casilla(Coordenada(0, 0)).colocar_mina()
        t.casilla(Coordenada(2, 2)).colocar_mina()
        t.casilla(Coordenada(1, 1)).alternar_bandera()
        t.casilla(Coordenada(0, 1)).descubrir()
        t.casilla(Coordenada(0, 2)).descubrir()
        self.assertEqual(t.total_minas, 2)
        self.assertEqual(t.total_banderas, 1)
        self.assertEqual(t.total_descubiertas, 2)

    def test_repr(self):
        self.assertEqual(repr(Tablero(2, 3)), "Tablero(2x3)")


if __name__ == "__main__":
    unittest.main()
