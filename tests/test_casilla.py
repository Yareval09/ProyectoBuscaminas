import unittest

from src.modelo.tablero.Casilla import Casilla
from src.modelo.tablero.EstadoCasilla import EstadoCasilla


class PruebasCasilla(unittest.TestCase):

    def test_estado_inicial(self):
        c = Casilla()
        self.assertFalse(c.tiene_mina)
        self.assertEqual(c.minas_vecinas, 0)
        self.assertTrue(c.esta_cubierta)
        self.assertFalse(c.esta_descubierta)
        self.assertFalse(c.tiene_bandera)
        self.assertIs(c.estado, EstadoCasilla.CUBIERTA)

    def test_crear_con_mina(self):
        self.assertTrue(Casilla(tiene_mina=True).tiene_mina)

    def test_colocar_mina(self):
        c = Casilla()
        c.colocar_mina()
        self.assertTrue(c.tiene_mina)

    def test_establecer_minas_vecinas_en_rango(self):
        c = Casilla()
        for cantidad in (0, 1, 8):
            c.establecer_minas_vecinas(cantidad)
            self.assertEqual(c.minas_vecinas, cantidad)

    def test_minas_vecinas_fuera_de_rango_lanza_error(self):
        c = Casilla()
        for cantidad in (-1, 9):
            with self.assertRaises(ValueError):
                c.establecer_minas_vecinas(cantidad)

    def test_es_vacia_solo_sin_mina_y_sin_vecinas(self):
        self.assertTrue(Casilla().es_vacia)
        con_vecinas = Casilla()
        con_vecinas.establecer_minas_vecinas(2)
        self.assertFalse(con_vecinas.es_vacia)
        self.assertFalse(Casilla(tiene_mina=True).es_vacia)

    def test_descubrir(self):
        c = Casilla()
        c.descubrir()
        self.assertTrue(c.esta_descubierta)
        self.assertFalse(c.puede_descubrirse())

    def test_descubrir_dos_veces_lanza_error(self):
        c = Casilla()
        c.descubrir()
        with self.assertRaises(ValueError):
            c.descubrir()

    def test_poner_y_quitar_bandera(self):
        c = Casilla()
        c.alternar_bandera()
        self.assertTrue(c.tiene_bandera)
        c.alternar_bandera()
        self.assertTrue(c.esta_cubierta)

    def test_casilla_con_bandera_no_se_descubre(self):
        c = Casilla()
        c.alternar_bandera()
        self.assertFalse(c.puede_descubrirse())
        with self.assertRaises(ValueError):
            c.descubrir()
        self.assertTrue(c.tiene_bandera)

    def test_bandera_en_descubierta_lanza_error(self):
        c = Casilla()
        c.descubrir()
        with self.assertRaises(ValueError):
            c.alternar_bandera()

    def test_repr_incluye_los_datos(self):
        texto = repr(Casilla(tiene_mina=True))
        self.assertIn("mina=True", texto)
        self.assertIn("CUBIERTA", texto)


if __name__ == "__main__":
    unittest.main()
