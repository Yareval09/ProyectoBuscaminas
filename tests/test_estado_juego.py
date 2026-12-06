import unittest

from src.modelo.eventos.EventoJuego import EventoJuego
from src.modelo.juego.EstadoJuego import EstadoJuego


class PruebasEstadoJuego(unittest.TestCase):

    def test_solo_ganada_y_perdida_estan_terminadas(self):
        self.assertFalse(EstadoJuego.SIN_INICIAR.esta_terminada())
        self.assertFalse(EstadoJuego.EN_CURSO.esta_terminada())
        self.assertTrue(EstadoJuego.GANADA.esta_terminada())
        self.assertTrue(EstadoJuego.PERDIDA.esta_terminada())

    def test_los_cuatro_estados_existen(self):
        self.assertEqual(
            {e.name for e in EstadoJuego},
            {"SIN_INICIAR", "EN_CURSO", "GANADA", "PERDIDA"},
        )


class PruebasEventoJuego(unittest.TestCase):

    def test_los_seis_eventos_existen(self):
        self.assertEqual(
            {e.name for e in EventoJuego},
            {"NUEVA_PARTIDA", "PARTIDA_INICIADA", "CASILLA_DESCUBIERTA",
             "BANDERA_MODIFICADA", "VICTORIA", "DERROTA"},
        )


if __name__ == "__main__":
    unittest.main()
