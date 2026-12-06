import unittest

from src.modelo.tablero.EstadoCasilla import EstadoCasilla


class PruebasEstadoCasilla(unittest.TestCase):

    def test_solo_cubierta_puede_descubrirse(self):
        self.assertTrue(EstadoCasilla.CUBIERTA.puede_descubrirse())
        self.assertFalse(EstadoCasilla.CON_BANDERA.puede_descubrirse())
        self.assertFalse(EstadoCasilla.DESCUBIERTA.puede_descubrirse())

    def test_descubierta_no_puede_alternar_bandera(self):
        self.assertTrue(EstadoCasilla.CUBIERTA.puede_alternar_bandera())
        self.assertTrue(EstadoCasilla.CON_BANDERA.puede_alternar_bandera())
        self.assertFalse(EstadoCasilla.DESCUBIERTA.puede_alternar_bandera())

    def test_descubrir_cubierta(self):
        self.assertIs(EstadoCasilla.CUBIERTA.descubrir(), EstadoCasilla.DESCUBIERTA)

    def test_descubrir_con_bandera_lanza_error(self):
        with self.assertRaises(ValueError):
            EstadoCasilla.CON_BANDERA.descubrir()

    def test_descubrir_descubierta_lanza_error(self):
        with self.assertRaises(ValueError):
            EstadoCasilla.DESCUBIERTA.descubrir()

    def test_poner_bandera(self):
        self.assertIs(EstadoCasilla.CUBIERTA.alternar_bandera(), EstadoCasilla.CON_BANDERA)

    def test_quitar_bandera(self):
        self.assertIs(EstadoCasilla.CON_BANDERA.alternar_bandera(), EstadoCasilla.CUBIERTA)

    def test_alternar_bandera_en_descubierta_lanza_error(self):
        with self.assertRaises(ValueError):
            EstadoCasilla.DESCUBIERTA.alternar_bandera()


if __name__ == "__main__":
    unittest.main()
