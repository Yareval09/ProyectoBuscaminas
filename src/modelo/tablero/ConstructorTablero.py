from src.modelo.colocacion.ColocacionMinas import ColocacionMinas
from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.tablero.Tablero import Tablero


class ConstructorTablero:
    """Construye un tablero listo para jugar a partir de una configuración.

    Recibe la estrategia de colocación al crearse, así que para cambiar cómo se
    colocan las minas basta pasarle otra estrategia.
    """

    def __init__(self, estrategia: ColocacionMinas) -> None:
        self._estrategia = estrategia

    def construir(self, configuracion: ConfiguracionDificultad, excluidas=frozenset()) -> Tablero:
        """Crea el tablero, coloca las minas y calcula las minas vecinas de cada casilla."""
        # Tablero nuevo, con todas las casillas cubiertas y sin minas
        tablero = Tablero(configuracion.filas, configuracion.columnas)

        # La estrategia decide dónde van las minas
        self._estrategia.colocar_minas(tablero, configuracion.minas, excluidas)

        # Para cada casilla, contar cuántas vecinas tienen mina y guardar el número
        for coordenada in tablero.coordenadas():
            casilla = tablero.casilla(coordenada)
            vecinas = tablero.casillas_vecinas(coordenada)  # en bordes y esquinas son menos de 8
            cantidad = sum(1 for vecina in vecinas if vecina.tiene_mina)
            casilla.establecer_minas_vecinas(cantidad)

        return tablero