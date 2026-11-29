import random

from src.modelo.colocacion.ColocacionMinas import ColocacionMinas
from src.modelo.tablero.Tablero import Tablero


class ColocacionAleatoria(ColocacionMinas):
    """Coloca las minas en casillas elegidas al azar, sin repetir.

    Asume un tablero sin minas: es el caso de ConstructorTablero, que siempre
    crea uno nuevo.
    """

    def colocar_minas(self, tablero: Tablero, cantidad_minas: int) -> None:
        """Elige `cantidad_minas` casillas distintas al azar y les pone una mina.

        Lanza ValueError si la cantidad es menor que 1 o no cabe en el tablero.
        """
        # Debe haber al menos una mina y al menos una casilla libre
        if cantidad_minas < 1 or cantidad_minas >= tablero.total_casillas:
            raise ValueError(f"cantidad de minas inválida: {cantidad_minas}")

        # sample necesita una lista, y tablero.coordenadas() entrega las coordenadas una por una
        todas_las_coordenadas = list(tablero.coordenadas())

        # random.sample elige sin repetir
        coordenadas_con_mina = random.sample(todas_las_coordenadas, cantidad_minas)

        # Poner una mina en la casilla de cada coordenada elegida
        for coordenada in coordenadas_con_mina:
            tablero.casilla(coordenada).colocar_mina()