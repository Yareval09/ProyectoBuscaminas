import unittest

from src.modelo.colocacion.ColocacionAleatoria import ColocacionAleatoria
from src.modelo.tablero.Coordenada import Coordenada
from src.modelo.tablero.Tablero import Tablero


class PruebasColocacionAleatoria(unittest.TestCase):

    def test_coloca_la_cantidad_pedida(self):
        tablero = Tablero(9, 9)
        ColocacionAleatoria().colocar_minas(tablero, 10)
        self.assertEqual(tablero.total_minas, 10)

    def test_no_repite_casillas(self):
        # Con 80 minas en 81 casillas, cualquier repetición haría bajar el total
        for _ in range(50):
            tablero = Tablero(9, 9)
            ColocacionAleatoria().colocar_minas(tablero, 80)
            self.assertEqual(tablero.total_minas, 80)

    def test_cero_minas_lanza_error(self):
        with self.assertRaises(ValueError):
            ColocacionAleatoria().colocar_minas(Tablero(9, 9), 0)

    def test_tantas_minas_como_casillas_lanza_error(self):
        with self.assertRaises(ValueError):
            ColocacionAleatoria().colocar_minas(Tablero(9, 9), 81)

    def test_no_coloca_minas_en_las_excluidas(self):
        # Se excluye una zona de 3x3 y se repite muchas veces para que el azar no la esconda
        zona = {Coordenada(f, c) for f in range(3) for c in range(3)}
        for _ in range(100):
            tablero = Tablero(9, 9)
            ColocacionAleatoria().colocar_minas(tablero, 10, zona)
            self.assertEqual(tablero.total_minas, 10)
            for coordenada in zona:
                self.assertFalse(tablero.casilla(coordenada).tiene_mina)

    def test_excluidas_sin_espacio_suficiente_lanza_error(self):
        # En un 3x3 con 8 casillas excluidas solo queda 1 libre: no caben 2 minas
        excluidas = {Coordenada(f, c) for f in range(3) for c in range(3)} - {Coordenada(2, 2)}
        with self.assertRaises(ValueError):
            ColocacionAleatoria().colocar_minas(Tablero(3, 3), 2, excluidas)

    def test_sin_excluidas_funciona_como_antes(self):
        tablero = Tablero(9, 9)
        ColocacionAleatoria().colocar_minas(tablero, 10)
        self.assertEqual(tablero.total_minas, 10)


if __name__ == "__main__":
    unittest.main()
