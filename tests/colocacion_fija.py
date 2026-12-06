from src.modelo.colocacion.ColocacionMinas import ColocacionMinas
from src.modelo.tablero.Coordenada import Coordenada
from src.modelo.tablero.Tablero import Tablero


class ColocacionFija(ColocacionMinas):
    """Coloca las minas en coordenadas dadas, para pruebas deterministas.

    Ignora `excluidas`: en las pruebas, la posición de las minas la decide
    quien escribe la prueba.
    """

    def __init__(self, coordenadas: list[Coordenada]) -> None:
        self._coordenadas = coordenadas

    def colocar_minas(self, tablero: Tablero, cantidad_minas: int, excluidas=frozenset()) -> None:
        # Si no coinciden, la prueba está mal escrita: mejor enterarse
        if len(self._coordenadas) != cantidad_minas:
            raise ValueError("la cantidad de minas no coincide con las coordenadas dadas")
        for coordenada in self._coordenadas:
            tablero.casilla(coordenada).colocar_mina()
