from src.modelo.tablero.Tablero import Tablero


class EvaluadorVictoria:
    """Indica si en un tablero ya se descubrieron todas las casillas sin mina.

    No revisa la derrota: Juego termina la partida en cuanto se descubre una
    mina, antes de llamar a este evaluador.
    """

    def hay_victoria(self, tablero: Tablero) -> bool:
        """True si las casillas descubiertas son todas las que no tienen mina."""
        # Las banderas no cuentan: solo importa cuántas casillas están descubiertas
        return tablero.total_descubiertas == tablero.total_casillas - tablero.total_minas