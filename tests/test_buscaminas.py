"""Pruebas unitarias del modelo de Buscaminas. Ejecutar con: python -m unittest discover -s tests -v"""
import unittest

from src.modelo.colocacion.ColocacionAleatoria import ColocacionAleatoria
from src.modelo.colocacion.ColocacionMinas import ColocacionMinas
from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.dificultad.NivelesDificultad import NivelesDificultad
from src.modelo.juego.EstadoJuego import EstadoJuego
from src.modelo.juego.EvaluadorVictoria import EvaluadorVictoria
from src.modelo.juego.Juego import Juego
from src.modelo.tablero.Casilla import Casilla
from src.modelo.tablero.CasillasVacias import CasillasVacias
from src.modelo.tablero.ConstructorTablero import ConstructorTablero
from src.modelo.tablero.Coordenada import Coordenada
from src.modelo.tablero.EstadoCasilla import EstadoCasilla
from src.modelo.tablero.Tablero import Tablero
from src.modelo.tiempo.Temporizador import Temporizador


class ColocacionFija(ColocacionMinas):
    """Estrategia determinista para que las pruebas no dependan del azar."""

    def colocar_minas(self, tablero, cantidad_minas, excluidas=frozenset()):
        candidatas = [Coordenada(2, 2), Coordenada(0, 2), Coordenada(2, 0),
                      Coordenada(2, 1), Coordenada(1, 2)]
        elegidas = [c for c in candidatas if c not in excluidas][:cantidad_minas]
        if len(elegidas) != cantidad_minas:
            raise ValueError("No hay suficientes posiciones para las minas")
        for coordenada in elegidas:
            tablero.casilla(coordenada).colocar_mina()


def crear_juego(estrategia=None):
    constructor = ConstructorTablero(estrategia or ColocacionFija())
    return Juego(constructor, CasillasVacias(), Temporizador(), EvaluadorVictoria())


class TestCoordenada(unittest.TestCase):
    def test_vecinas_de_esquina(self):
        self.assertEqual(len(list(Coordenada(0, 0).adyacentes())), 3)

    def test_vecinas_del_centro(self):
        self.assertEqual(len(list(Coordenada(1, 1).adyacentes())), 8)

    def test_rechaza_coordenada_negativa(self):
        with self.assertRaises(ValueError):
            Coordenada(-1, 0)

    def test_rechaza_booleano(self):
        with self.assertRaises(TypeError):
            Coordenada(True, 0)


class TestCasilla(unittest.TestCase):
    def test_estado_inicial(self):
        casilla = Casilla()
        self.assertEqual(casilla.estado, EstadoCasilla.CUBIERTA)

    def test_descubrir_casilla(self):
        casilla = Casilla()
        casilla.descubrir()
        self.assertTrue(casilla.esta_descubierta)

    def test_no_descubre_casilla_con_bandera(self):
        casilla = Casilla()
        casilla.alternar_bandera()
        with self.assertRaises(ValueError):
            casilla.descubrir()

    def test_alternar_bandera(self):
        casilla = Casilla()
        casilla.alternar_bandera()
        self.assertTrue(casilla.tiene_bandera)
        casilla.alternar_bandera()
        self.assertTrue(casilla.esta_cubierta)

    def test_no_permite_bandera_en_descubierta(self):
        casilla = Casilla()
        casilla.descubrir()
        with self.assertRaises(ValueError):
            casilla.alternar_bandera()

    def test_valida_minas_vecinas(self):
        casilla = Casilla()
        for cantidad in (-1, 9):
            with self.subTest(cantidad=cantidad), self.assertRaises(ValueError):
                casilla.establecer_minas_vecinas(cantidad)


class TestTablero(unittest.TestCase):
    def test_dimensiones_y_conteos_iniciales(self):
        tablero = Tablero(3, 4)
        self.assertEqual(tablero.total_casillas, 12)
        self.assertEqual(tablero.total_minas, 0)
        self.assertEqual(tablero.total_banderas, 0)

    def test_vecinas_en_esquina_y_centro(self):
        tablero = Tablero(3, 3)
        self.assertEqual(len(tablero.vecinas(Coordenada(0, 0))), 3)
        self.assertEqual(len(tablero.vecinas(Coordenada(1, 1))), 8)

    def test_rechaza_dimensiones_invalidas(self):
        for dimensiones in ((0, 3), (3, 0), (True, 3)):
            with self.subTest(dimensiones=dimensiones), self.assertRaises((ValueError, TypeError)):
                Tablero(*dimensiones)

    def test_rechaza_coordenada_fuera_del_tablero(self):
        with self.assertRaises(IndexError):
            Tablero(2, 2).casilla(Coordenada(2, 0))


class TestConfiguracionYColocacion(unittest.TestCase):
    def test_niveles_por_defecto(self):
        niveles = NivelesDificultad()
        self.assertEqual((niveles.obtener("Facil").filas, niveles.obtener("Facil").columnas,
                          niveles.obtener("Facil").minas), (9, 9, 10))
        self.assertEqual((niveles.obtener("Medio").filas, niveles.obtener("Medio").columnas,
                          niveles.obtener("Medio").minas), (16, 16, 40))
        self.assertEqual((niveles.obtener("Dificil").filas, niveles.obtener("Dificil").columnas,
                          niveles.obtener("Dificil").minas), (16, 30, 99))

    def test_configuracion_no_permite_mas_minas_que_casillas(self):
        with self.assertRaises(ValueError):
            ConfiguracionDificultad(2, 2, 4, "Inválida")

    def test_colocacion_aleatoria_respeta_cantidad_y_exclusiones(self):
        tablero = Tablero(5, 5)
        excluida = {Coordenada(0, 0)}
        ColocacionAleatoria().colocar_minas(tablero, 5, excluida)
        self.assertEqual(tablero.total_minas, 5)
        self.assertFalse(tablero.casilla(Coordenada(0, 0)).tiene_mina)

    def test_colocacion_aleatoria_rechaza_cantidad_invalida(self):
        with self.assertRaises(ValueError):
            ColocacionAleatoria().colocar_minas(Tablero(2, 2), 4)

    def test_constructor_calcula_numeros_vecinos(self):
        config = ConfiguracionDificultad(3, 3, 1, "Prueba")
        tablero = ConstructorTablero(ColocacionFija()).construir(config, {Coordenada(0, 0), Coordenada(0, 1), Coordenada(1, 0), Coordenada(1, 1)})
        self.assertEqual(tablero.casilla(Coordenada(1, 1)).minas_vecinas, 1)


class TestExpansion(unittest.TestCase):
    def test_expande_region_vacia_y_revela_numeros_limite(self):
        tablero = Tablero(3, 3)
        tablero.casilla(Coordenada(2, 2)).colocar_mina()
        for coordenada in tablero.coordenadas():
            tablero.casilla(coordenada).establecer_minas_vecinas(
                sum(v.tiene_mina for v in tablero.casillas_vecinas(coordenada)))
        descubiertas = CasillasVacias().expandir(tablero, Coordenada(0, 0))
        self.assertGreater(len(descubiertas), 1)
        self.assertTrue(all(tablero.casilla(c).esta_descubierta for c in descubiertas))
        self.assertFalse(tablero.casilla(Coordenada(2, 2)).esta_descubierta)

    def test_no_expande_casilla_con_bandera(self):
        tablero = Tablero(2, 2)
        origen = Coordenada(0, 0)
        tablero.casilla(origen).alternar_bandera()
        self.assertEqual(CasillasVacias().expandir(tablero, origen), [])
        self.assertTrue(tablero.casilla(origen).tiene_bandera)


class TestJuego(unittest.TestCase):
    def setUp(self):
        self.juego = crear_juego()
        self.config = ConfiguracionDificultad(3, 3, 2, "Prueba")
        self.juego.nueva_partida(self.config)

    def tearDown(self):
        self.juego.temporizador.detener()

    def test_primer_clic_es_seguro(self):
        self.juego.descubrir_casilla(Coordenada(0, 0))
        self.assertFalse(self.juego.tablero.casilla(Coordenada(0, 0)).tiene_mina)
        self.assertEqual(self.juego.tablero.casilla(Coordenada(0, 0)).minas_vecinas, 0)

    def test_bandera_antes_del_primer_clic_se_conserva(self):
        marcada = Coordenada(1, 2)
        self.juego.alternar_bandera(marcada)
        self.juego.descubrir_casilla(Coordenada(0, 0))
        self.assertTrue(self.juego.tablero.casilla(marcada).tiene_bandera)

    def test_descubrir_mina_produce_derrota(self):
        self.juego.descubrir_casilla(Coordenada(0, 0))
        self.juego.descubrir_casilla(Coordenada(2, 2))
        self.assertEqual(self.juego.obtener_estado(), EstadoJuego.PERDIDA)
        self.assertTrue(self.juego.tablero.casilla(Coordenada(2, 2)).esta_descubierta)

    def test_no_acepta_jugadas_despues_de_terminar(self):
        self.juego.descubrir_casilla(Coordenada(0, 0))
        self.juego.descubrir_casilla(Coordenada(2, 2))
        antes = self.juego.tablero.total_banderas
        self.juego.alternar_bandera(Coordenada(1, 1))
        self.assertEqual(self.juego.tablero.total_banderas, antes)

    def test_coordenada_fuera_del_tablero_se_ignora(self):
        self.juego.descubrir_casilla(Coordenada(3, 0))
        self.assertEqual(self.juego.obtener_estado(), EstadoJuego.SIN_INICIAR)

    def test_gana_al_descubrir_todas_las_casillas_sin_mina(self):
        juego = crear_juego()
        juego.nueva_partida(ConfiguracionDificultad(3, 3, 1, "Prueba"))
        # La expansión desde la esquina revela las ocho casillas seguras.
        juego.descubrir_casilla(Coordenada(0, 0))
        self.assertEqual(juego.obtener_estado(), EstadoJuego.GANADA)
        juego.temporizador.detener()

    def test_victoria_se_calcula_sin_contar_banderas(self):
        tablero = Tablero(2, 2)
        tablero.casilla(Coordenada(1, 1)).colocar_mina()
        tablero.casilla(Coordenada(0, 0)).alternar_bandera()
        self.assertFalse(EvaluadorVictoria().hay_victoria(tablero))


if __name__ == "__main__":
    unittest.main()
