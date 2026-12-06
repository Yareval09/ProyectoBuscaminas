import unittest

from src.controlador.ControladorJuego import ControladorJuego
from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.eventos.EventoJuego import EventoJuego
from src.modelo.juego.EstadoJuego import EstadoJuego
from src.modelo.tablero.Coordenada import Coordenada
from tests.test_juego import crear_juego


class JuegoEspia:
    """Juego falso: solo anota que le pide el controlador."""

    def __init__(self):
        self.llamadas = []

    def nueva_partida(self, dificultad):
        self.llamadas.append(("nueva_partida", dificultad))

    def descubrir_casilla(self, coordenada):
        self.llamadas.append(("descubrir_casilla", coordenada))

    def alternar_bandera(self, coordenada):
        self.llamadas.append(("alternar_bandera", coordenada))


class PruebasControladorJuego(unittest.TestCase):

    def setUp(self):
        self.juego = JuegoEspia()
        self.controlador = ControladorJuego(self.juego)

    def test_nueva_partida_se_delega_al_juego(self):
        configuracion = ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre="x")
        self.controlador.nueva_partida(configuracion)
        self.assertEqual(self.juego.llamadas, [("nueva_partida", configuracion)])

    def test_clic_izquierdo_descubre_la_casilla(self):
        self.controlador.clic_izquierdo(2, 3)
        self.assertEqual(self.juego.llamadas, [("descubrir_casilla", Coordenada(2, 3))])

    def test_clic_derecho_alterna_la_bandera(self):
        self.controlador.clic_derecho(4, 1)
        self.assertEqual(self.juego.llamadas, [("alternar_bandera", Coordenada(4, 1))])

    def test_coordenada_invalida_propaga_el_error(self):
        with self.assertRaises(ValueError):
            self.controlador.clic_izquierdo(-1, 0)
        self.assertEqual(self.juego.llamadas, [])


class PruebasControladorConJuegoReal(unittest.TestCase):

    def test_los_clics_llegan_al_modelo(self):
        juego, configuracion, temporizador, espia = crear_juego([(0, 0), (0, 2)])
        controlador = ControladorJuego(juego)
        controlador.nueva_partida(configuracion)
        controlador.clic_izquierdo(0, 1)
        self.assertIs(juego.obtener_estado(), EstadoJuego.EN_CURSO)
        controlador.clic_derecho(3, 3)
        self.assertEqual(juego.obtener_tablero().total_banderas, 1)
        controlador.clic_izquierdo(0, 0)
        self.assertEqual(espia.eventos[-1], EventoJuego.DERROTA)


if __name__ == "__main__":
    unittest.main()
