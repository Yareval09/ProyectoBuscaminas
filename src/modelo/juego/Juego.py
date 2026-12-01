from .EstadoJuego import EstadoJuego
from ..eventos.EventoJuego import EventoJuego
from ..eventos.Observador import Observador
from ..dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from ..tablero.Coordenada import Coordenada


class Juego:
    
    # Inicio del juego
    def __init__(self, constructor_tablero, expansion, temporizador, evaluador_victoria):
        self.estado = EstadoJuego.SIN_INICIAR
        self.observadores = []
        self.tablero = None
        self.dificultad = None
        self.minas_colocadas = False
        self.constructor_tablero = constructor_tablero
        self.expansion = expansion
        self.temporizador = temporizador
        self.evaluador_victoria = evaluador_victoria

    # Consulta de los estados de la partida
    def obtener_estado(self) -> EstadoJuego:
        return self.estado

    def obtener_tablero(self):
        return self.tablero

    def obtener_tiempo(self) -> int:
        return self.temporizador.obtener_tiempo()

    # Registro y eliminacion de observadores
    def agregar_observador(self, observador: Observador) -> None:
        if observador not in self.observadores:
            self.observadores.append(observador)

    def eliminar_observador(self, observador: Observador) -> None:
        if observador in self.observadores:
            self.observadores.remove(observador)

    # Notificaciones de eventos
    def notificar_observadores(self, evento: EventoJuego) -> None:
        for observador in self.observadores.copy():
            observador.actualizar(evento)

    # Creacion de una nueva partida
    def nueva_partida(self, dificultad: ConfiguracionDificultad) -> None:
        tablero = self.constructor_tablero.construir(dificultad)
        self.temporizador.reiniciar()
        self.tablero = tablero
        self.dificultad = dificultad
        self.minas_colocadas = False
        self.estado = EstadoJuego.SIN_INICIAR
        self.notificar_observadores(EventoJuego.NUEVA_PARTIDA)

    # Validacion de la partida
    def _jugada_valida(self, coordenada: Coordenada) -> bool:
        return (self.tablero is not None
                 and not self.estado.esta_terminada()
                 and self.tablero.contiene(coordenada))

    # Colocacion de las minas en el primer clic (el primer clic siempre es seguro)
    def _colocar_minas(self, coordenada: Coordenada) -> None:
        tablero_anterior = self.tablero

        # Se protege la casilla pulsada y sus vecinas, asi la casilla pulsada
        # queda con 0 minas alrededor y siempre se abre una zona
        zona_segura = {coordenada, *tablero_anterior.vecinas(coordenada)}
        try:
            tablero = self.constructor_tablero.construir(self.dificultad, zona_segura)
        except ValueError:
            # Si no caben las minas fuera de la zona, solo se protege la casilla pulsada
            tablero = self.constructor_tablero.construir(self.dificultad, {coordenada})

        # Se conservan las banderas que el jugador puso antes del primer clic
        for posicion in tablero_anterior.coordenadas():
            if tablero_anterior.casilla(posicion).tiene_bandera:
                tablero.casilla(posicion).alternar_bandera()

        self.tablero = tablero
        self.minas_colocadas = True

    # Inicio del temporizador
    def _iniciar_partida(self) -> None:
        if self.estado == EstadoJuego.SIN_INICIAR:
            self.temporizador.iniciar()
            self.estado = EstadoJuego.EN_CURSO
            self.notificar_observadores(EventoJuego.PARTIDA_INICIADA)

    # Descubrimiento de casillas
    def descubrir_casilla(self, coordenada: Coordenada) -> None:
        if not self._jugada_valida(coordenada):
            return

        casilla = self.tablero.casilla(coordenada)
        if not casilla.puede_descubrirse():
            return

        # Primer clic: ahora se colocan las minas (el tablero se reemplaza)
        if not self.minas_colocadas:
            self._colocar_minas(coordenada)
            casilla = self.tablero.casilla(coordenada)

        self._iniciar_partida()

        # Derrota al descubrir mina
        if casilla.tiene_mina:
            casilla.descubrir()
            self._finalizar_partida(EstadoJuego.PERDIDA)
            return

        # Expansion de casillas vacias
        self.expansion.expandir(self.tablero, coordenada)

        # Validacion de victoria
        if self.evaluador_victoria.hay_victoria(self.tablero):
            self._finalizar_partida(EstadoJuego.GANADA)
        else:
            self.notificar_observadores(EventoJuego.CASILLA_DESCUBIERTA)

    # Colocacion de banderas
    def alternar_bandera(self, coordenada: Coordenada) -> None:
        if not self._jugada_valida(coordenada):
            return

        casilla = self.tablero.casilla(coordenada)
        if not casilla.estado.puede_alternar_bandera():
            return

        self._iniciar_partida()
        casilla.alternar_bandera()
        self.notificar_observadores(EventoJuego.BANDERA_MODIFICADA)

    # Fin de la partida
    def _finalizar_partida(self, estado: EstadoJuego) -> None:
        self.temporizador.detener()
        self.estado = estado

        if estado == EstadoJuego.GANADA:
            self.notificar_observadores(EventoJuego.VICTORIA)
        else:
            self.notificar_observadores(EventoJuego.DERROTA)