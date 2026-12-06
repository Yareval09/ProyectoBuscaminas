from abc import ABC, abstractmethod

from src.modelo.tablero.Tablero import Tablero


class ColocacionMinas(ABC):
    """Estrategia abstracta para colocar minas en un tablero (patrón Strategy).

    Cada subclase define una forma distinta de elegir dónde van las minas
    (por ejemplo, al azar o en posiciones fijas para pruebas), sin que
    quien la use tenga que cambiar.
    """

    @abstractmethod
    def colocar_minas(self, tablero: Tablero, cantidad_minas: int, excluidas=frozenset()) -> None:
        """Coloca `cantidad_minas` minas en el tablero, sin usar las coordenadas `excluidas`."""
        pass