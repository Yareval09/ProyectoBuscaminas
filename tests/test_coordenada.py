import unittest
from dataclasses import FrozenInstanceError

from src.modelo.tablero.Coordenada import Coordenada


class PruebasCoordenada(unittest.TestCase):

    def test_coordenada_valida(self):
        c = Coordenada(2, 3)
        self.assertEqual((c.fila, c.columna), (2, 3))

    def test_cero_es_valido(self):
        c = Coordenada(0, 0)
        self.assertEqual((c.fila, c.columna), (0, 0))

    def test_fila_negativa_lanza_error(self):
        with self.assertRaises(ValueError):
            Coordenada(-1, 0)

    def test_columna_negativa_lanza_error(self):
        with self.assertRaises(ValueError):
            Coordenada(0, -1)

    def test_no_entero_lanza_error(self):
        with self.assertRaises(TypeError):
            Coordenada("1", 0)
        with self.assertRaises(TypeError):
            Coordenada(0, 1.5)

    def test_booleano_no_cuenta_como_entero(self):
        with self.assertRaises(TypeError):
            Coordenada(True, 0)

    def test_es_inmutable(self):
        c = Coordenada(1, 1)
        with self.assertRaises(FrozenInstanceError):
            c.fila = 5

    def test_igualdad_y_hash(self):
        # Importa porque las coordenadas se guardan en conjuntos (la zona segura)
        self.assertEqual(Coordenada(1, 2), Coordenada(1, 2))
        self.assertEqual(len({Coordenada(1, 2), Coordenada(1, 2)}), 1)

    def test_orden_por_fila_y_luego_columna(self):
        self.assertLess(Coordenada(0, 5), Coordenada(1, 0))
        self.assertLess(Coordenada(1, 0), Coordenada(1, 1))

    def test_desplazada(self):
        self.assertEqual(Coordenada(2, 2).desplazada(1, -1), Coordenada(3, 1))

    def test_desplazada_a_negativo_lanza_error(self):
        with self.assertRaises(ValueError):
            Coordenada(0, 0).desplazada(-1, 0)

    def test_adyacentes_del_centro_son_8(self):
        vecinas = set(Coordenada(1, 1).adyacentes())
        self.assertEqual(len(vecinas), 8)
        self.assertNotIn(Coordenada(1, 1), vecinas)

    def test_adyacentes_de_esquina_son_3(self):
        self.assertEqual(
            set(Coordenada(0, 0).adyacentes()),
            {Coordenada(0, 1), Coordenada(1, 0), Coordenada(1, 1)},
        )

    def test_adyacentes_de_borde_son_5(self):
        self.assertEqual(len(list(Coordenada(0, 2).adyacentes())), 5)
        self.assertEqual(len(list(Coordenada(2, 0).adyacentes())), 5)

    def test_adyacentes_no_filtra_el_limite_superior(self):
        # Coordenada no conoce el tamaño del tablero: eso lo filtra Tablero.vecinas
        self.assertEqual(len(list(Coordenada(50, 50).adyacentes())), 8)


if __name__ == "__main__":
    unittest.main()
