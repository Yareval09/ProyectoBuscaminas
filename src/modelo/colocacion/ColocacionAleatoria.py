import random

from src.modelo.colocacion.ColocacionMinas import ColocacionMinas
from src.modelo.tablero.Tablero import Tablero


class ColocacionAleatoria(ColocacionMinas):
    """Coloca las minas en casillas elegidas al azar, sin repetir.

    Asume un tablero sin minas: es el caso de ConstructorTablero, que siempre
    crea uno nuevo.
    """

    def colocar_minas(self, tablero: Tablero, cantidad_minas: int, excluidas=frozenset()) -> None:
        """Elige `cantidad_minas` casillas distintas al azar y les pone una mina.

        Lanza ValueError si la cantidad es menor que 1 o no cabe en el tablero.
        """
        disponibles = [c for c in tablero.coordenadas() if c not in excluidas]

        if (cantidad_minas < 1
                or cantidad_minas >= tablero.total_casillas
                or cantidad_minas > len(disponibles)):
            raise ValueError(f"cantidad de minas inválida: {cantidad_minas}")

        coordenadas_con_mina = random.sample(disponibles, cantidad_minas)

        # Poner una mina en la casilla de cada coordenada elegida
        for coordenada in coordenadas_con_mina:
            tablero.casilla(coordenada).colocar_mina()