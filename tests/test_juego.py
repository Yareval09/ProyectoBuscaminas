import unittest

from src.modelo.colocacion.ColocacionAleatoria import ColocacionAleatoria
from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.dificultad.NivelesDificultad import NivelesDificultad
from src.modelo.eventos.EventoJuego import EventoJuego
from src.modelo.juego.EstadoJuego import EstadoJuego
from src.modelo.juego.EvaluadorVictoria import EvaluadorVictoria
from src.modelo.juego.Juego import Juego
from src.modelo.tablero.CasillasVacias import CasillasVacias
from src.modelo.tablero.ConstructorTablero import ConstructorTablero
from src.modelo.tablero.Coordenada import Coordenada
from tests.colocacion_fija import ColocacionFija
from tests.dobles import ObservadorEspia, TemporizadorFalso


def coord(fila, columna):
    return Coordenada(fila, columna)


def crear_juego(minas, filas=4, columnas=4):
    """Juego de prueba: minas fijas, temporizador falso y un observador espia."""
    configuracion = ConfiguracionDificultad(filas=filas, columnas=columnas, minas=len(minas), nombre="prueba")
    estrategia = ColocacionFija([coord(f, c) for f, c in minas])
    temporizador = TemporizadorFalso()
    juego = Juego(ConstructorTablero(estrategia), CasillasVacias(), temporizador, EvaluadorVictoria())
    espia = ObservadorEspia()
    juego.agregar_observador(espia)
    return juego, configuracion, temporizador, espia


class PruebasJuego(unittest.TestCase):
    """Tablero de 4x4 con minas en (0,0) y (0,2).

    La casilla (0,1) queda entre las dos minas, asi que muestra un 2: al descubrirla
    no se expande nada y la partida sigue. La casilla (3,3) esta vacia y expande.
    """

    def setUp(self):
        self.juego, self.config, self.temp, self.espia = crear_juego([(0, 0), (0, 2)])

    # ------------------------------------------------------------ consultas
    def test_estado_inicial(self):
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.SIN_INICIAR)
        self.assertIsNone(self.juego.obtener_tablero())

    def test_obtener_tiempo_pide_el_tiempo_al_temporizador(self):
        self.temp.tiempo = 7
        self.assertEqual(self.juego.obtener_tiempo(), 7)

    # ------------------------------------------------------------ nueva partida
    def test_nueva_partida(self):
        self.juego.nueva_partida(self.config)
        tablero = self.juego.obtener_tablero()
        self.assertEqual((tablero.filas, tablero.columnas), (4, 4))
        self.assertEqual(tablero.total_descubiertas, 0)
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.SIN_INICIAR)
        self.assertEqual(self.temp.llamadas, ["reiniciar"])
        self.assertEqual(self.espia.eventos, [EventoJuego.NUEVA_PARTIDA])

    def test_nueva_partida_cambia_de_nivel(self):
        self.juego.nueva_partida(self.config)
        otro = ConfiguracionDificultad(filas=3, columnas=3, minas=2, nombre="otro")
        self.juego.nueva_partida(otro)
        tablero = self.juego.obtener_tablero()
        self.assertEqual((tablero.filas, tablero.columnas), (3, 3))

    def test_se_puede_jugar_otra_vez_despues_de_terminar(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        self.juego.descubrir_casilla(coord(0, 0))               # pierde
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.PERDIDA)
        self.juego.nueva_partida(self.config)
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.SIN_INICIAR)
        self.juego.descubrir_casilla(coord(0, 1))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.EN_CURSO)
        self.assertEqual(self.temp.llamadas.count("reiniciar"), 2)

    # ------------------------------------------------------------ observadores
    def test_agregar_observador_no_lo_duplica(self):
        self.juego.agregar_observador(self.espia)
        self.juego.nueva_partida(self.config)
        self.assertEqual(self.espia.eventos.count(EventoJuego.NUEVA_PARTIDA), 1)

    def test_eliminar_observador(self):
        self.juego.eliminar_observador(self.espia)
        self.juego.nueva_partida(self.config)
        self.assertEqual(self.espia.eventos, [])

    # ------------------------------------------------------------ primer clic y temporizador
    def test_primer_clic_inicia_la_partida(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.EN_CURSO)
        self.assertEqual(self.temp.llamadas, ["reiniciar", "iniciar"])
        self.assertEqual(
            self.espia.eventos,
            [EventoJuego.NUEVA_PARTIDA, EventoJuego.PARTIDA_INICIADA, EventoJuego.CASILLA_DESCUBIERTA],
        )

    def test_casilla_con_numero_no_expande(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        tablero = self.juego.obtener_tablero()
        self.assertEqual(tablero.total_descubiertas, 1)
        self.assertEqual(tablero.casilla(coord(0, 1)).minas_vecinas, 2)

    def test_casilla_vacia_expande(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(3, 3))
        self.assertGreater(self.juego.obtener_tablero().total_descubiertas, 1)

    def test_el_temporizador_solo_se_inicia_una_vez(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        self.juego.descubrir_casilla(coord(3, 3))
        self.assertEqual(self.temp.llamadas.count("iniciar"), 1)

    def test_casilla_descubierta_no_se_vuelve_a_descubrir(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        self.juego.descubrir_casilla(coord(0, 1))
        self.assertEqual(self.espia.eventos.count(EventoJuego.CASILLA_DESCUBIERTA), 1)

    # ------------------------------------------------------------ derrota
    def test_pisar_una_mina_pierde(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        self.juego.descubrir_casilla(coord(0, 0))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.PERDIDA)
        self.assertEqual(self.espia.eventos[-1], EventoJuego.DERROTA)
        self.assertEqual(self.temp.llamadas.count("detener"), 1)
        self.assertTrue(self.juego.obtener_tablero().casilla(coord(0, 0)).esta_descubierta)

    # ------------------------------------------------------------ victoria
    def test_descubrir_todas_las_seguras_gana_sin_poner_banderas(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        tablero = self.juego.obtener_tablero()
        for c in tablero.coordenadas():
            if not tablero.casilla(c).tiene_mina:
                self.juego.descubrir_casilla(c)
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.GANADA)
        self.assertEqual(self.espia.eventos[-1], EventoJuego.VICTORIA)
        self.assertEqual(self.temp.llamadas.count("detener"), 1)
        self.assertEqual(tablero.total_banderas, 0)

    # ------------------------------------------------------------ el juego termina
    def test_tras_terminar_el_tablero_no_responde(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(0, 1))
        self.juego.descubrir_casilla(coord(0, 0))               # pierde
        eventos = len(self.espia.eventos)
        self.juego.descubrir_casilla(coord(3, 3))
        self.juego.alternar_bandera(coord(3, 3))
        self.assertEqual(len(self.espia.eventos), eventos)
        casilla = self.juego.obtener_tablero().casilla(coord(3, 3))
        self.assertFalse(casilla.esta_descubierta)
        self.assertFalse(casilla.tiene_bandera)

    # ------------------------------------------------------------ banderas
    def test_poner_y_quitar_bandera(self):
        self.juego.nueva_partida(self.config)
        self.juego.alternar_bandera(coord(3, 3))
        self.assertEqual(self.juego.obtener_tablero().total_banderas, 1)
        self.assertEqual(self.espia.eventos[-1], EventoJuego.BANDERA_MODIFICADA)
        self.juego.alternar_bandera(coord(3, 3))
        self.assertEqual(self.juego.obtener_tablero().total_banderas, 0)

    def test_poner_una_bandera_inicia_la_partida(self):
        # Decision del equipo: la bandera cuenta como primera jugada y arranca el reloj
        self.juego.nueva_partida(self.config)
        self.juego.alternar_bandera(coord(3, 3))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.EN_CURSO)
        self.assertEqual(self.temp.llamadas.count("iniciar"), 1)

    def test_casilla_con_bandera_no_se_descubre(self):
        self.juego.nueva_partida(self.config)
        self.juego.alternar_bandera(coord(0, 0))                # bandera sobre una mina
        self.juego.descubrir_casilla(coord(0, 0))
        self.assertNotIn(EventoJuego.DERROTA, self.espia.eventos)
        self.assertIsNot(self.juego.obtener_estado(), EstadoJuego.PERDIDA)
        self.assertTrue(self.juego.obtener_tablero().casilla(coord(0, 0)).tiene_bandera)

    def test_la_bandera_puesta_antes_del_primer_clic_se_conserva(self):
        self.juego.nueva_partida(self.config)
        self.juego.alternar_bandera(coord(3, 3))
        self.juego.descubrir_casilla(coord(0, 1))               # el tablero se reconstruye aqui
        self.assertTrue(self.juego.obtener_tablero().casilla(coord(3, 3)).tiene_bandera)

    def test_bandera_en_casilla_sin_mina_no_causa_derrota(self):
        self.juego.nueva_partida(self.config)
        self.juego.alternar_bandera(coord(3, 3))                # casilla segura
        self.juego.descubrir_casilla(coord(0, 1))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.EN_CURSO)

    # ------------------------------------------------------------ jugadas invalidas
    def test_coordenada_fuera_del_tablero_se_ignora(self):
        self.juego.nueva_partida(self.config)
        self.juego.descubrir_casilla(coord(99, 99))
        self.juego.alternar_bandera(coord(99, 99))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.SIN_INICIAR)
        self.assertEqual(self.espia.eventos, [EventoJuego.NUEVA_PARTIDA])

    def test_jugar_sin_haber_creado_partida_no_hace_nada(self):
        self.juego.descubrir_casilla(coord(0, 0))
        self.juego.alternar_bandera(coord(0, 0))
        self.assertIs(self.juego.obtener_estado(), EstadoJuego.SIN_INICIAR)
        self.assertEqual(self.espia.eventos, [])


class PruebasPrimerClicSeguro(unittest.TestCase):
    """Con colocacion aleatoria real: el primer clic nunca es mina y abre una zona."""

    def crear(self, configuracion):
        temporizador = TemporizadorFalso()
        juego = Juego(ConstructorTablero(ColocacionAleatoria()), CasillasVacias(), temporizador, EvaluadorVictoria())
        juego.nueva_partida(configuracion)
        return juego

    def test_primer_clic_nunca_es_mina_en_los_tres_niveles(self):
        niveles = NivelesDificultad().listar()
        for nivel in niveles:
            for fila in (0, nivel.filas // 2, nivel.filas - 1):
                for columna in (0, nivel.columnas // 2, nivel.columnas - 1):
                    for _ in range(10):
                        juego = self.crear(nivel)
                        juego.descubrir_casilla(coord(fila, columna))
                        tablero = juego.obtener_tablero()
                        self.assertIsNot(juego.obtener_estado(), EstadoJuego.PERDIDA)
                        self.assertEqual(tablero.total_minas, nivel.minas)
                        self.assertEqual(tablero.casilla(coord(fila, columna)).minas_vecinas, 0)
                        self.assertGreater(tablero.total_descubiertas, 1)

    def test_si_las_minas_no_caben_fuera_de_la_zona_solo_se_protege_la_casilla(self):
        # 3x3 con 5 minas: la zona segura del centro (9 casillas) no deja lugar para las minas
        configuracion = ConfiguracionDificultad(filas=3, columnas=3, minas=5, nombre="apretado")
        for _ in range(50):
            juego = self.crear(configuracion)
            juego.descubrir_casilla(coord(1, 1))
            self.assertIsNot(juego.obtener_estado(), EstadoJuego.PERDIDA)
            self.assertEqual(juego.obtener_tablero().total_minas, 5)


if __name__ == "__main__":
    unittest.main()
