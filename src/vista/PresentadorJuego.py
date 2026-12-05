from src.modelo.eventos.Observador import Observador
from src.modelo.eventos.EventoJuego import EventoJuego
from src.modelo.juego.EstadoJuego import EstadoJuego
from src.vista.FinPartida import FinPartida

class PresentadorJuego(Observador):

    #Constructor
    def __init__(self, juego, panel_tablero, panel_estado, master):
        self.juego = juego
        self.panel_tablero = panel_tablero
        self.panel_estado = panel_estado
        self.fin_partida = FinPartida(master)
        self._temporizador_programado = False

        self.juego.agregar_observador(self)

    #Método para recibir y provesar eventos
    def actualizar(self, evento: EventoJuego) -> None:

        if evento == EventoJuego.NUEVA_PARTIDA:
            self._actualizar_tablero()
            self._actualizar_estado()

        elif evento == EventoJuego.CASILLA_DESCUBIERTA:
            self._actualizar_tablero()
            self._actualizar_estado()

        elif evento == EventoJuego.BANDERA_MODIFICADA:
            self._actualizar_tablero()
            self._actualizar_estado()

        elif evento == EventoJuego.VICTORIA:
            self._actualizar_tablero()
            self._actualizar_estado()
            self.fin_partida.mostrar(
                True,
                self.juego.obtener_tiempo()
            )

        elif evento == EventoJuego.DERROTA:
            self._actualizar_tablero(mostrar_minas=True)
            self._actualizar_estado()
            self.fin_partida.mostrar(
                False,
                self.juego.obtener_tiempo()
            )

        elif evento == EventoJuego.PARTIDA_INICIADA:
            self._actualizar_estado()

            #De esta manera el cronometro comienza en la primera jugada y no cuando se abre el panel
            if not self._temporizador_programado:
                self._temporizador_programado = True

                self.panel_estado.after(
                    1000,
                    self._actualizar_reloj
                )

    #Método para actualizar el tablero.
    def _actualizar_tablero(self, mostrar_minas=False):
        tablero = self.juego.obtener_tablero()

        if tablero is None:
            return

        self.panel_tablero.actualizar_tablero(
            tablero,
            mostrar_minas=mostrar_minas,
            habilitado=not self.juego.obtener_estado().esta_terminada()
        )

    #Método para actualizar el estado de la Partida
    def _actualizar_estado(self):
        estado = self.juego.obtener_estado()
        tiempo = self.juego.obtener_tiempo()
        tablero = self.juego.obtener_tablero()

        if tablero is None:
            return

        minas_restantes = (
            tablero.total_minas - tablero.total_banderas
        )

        self.panel_estado.actualizar_estado(
            estado,
            tiempo,
            minas_restantes
        )

    #MÉTODO actualizar el reloj
    def _actualizar_reloj(self):
        estado = self.juego.obtener_estado()

        if estado == EstadoJuego.EN_CURSO:
            tiempo = self.juego.obtener_tiempo()

            self.panel_estado.actualizar_estado(
                estado,
                tiempo,
                self.juego.obtener_tablero().total_minas
                - self.juego.obtener_tablero().total_banderas
            )

            self.panel_estado.after(
                1000,
                self._actualizar_reloj
            )
        else:
            self._temporizador_programado = False