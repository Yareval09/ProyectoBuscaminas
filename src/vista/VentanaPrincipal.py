import tkinter as tk
from src.vista.PanelTablero import PanelTablero
from src.vista.PanelEstado import PanelEstado
from src.vista.SelectorDificultad import SelectorDificultad
from src.vista.PresentadorJuego import PresentadorJuego


class VentanaPrincipal(tk.Tk):

    #Constructor
    def __init__(self, controlador, juego):
        super().__init__()

        self.controlador = controlador
        self.juego = juego

        #Configuramos la ventana principal
        self.title("Buscaminas")
        self.geometry("900x650")
        self.resizable(True, True)

        #Creamos el panel de estado
        self.panel_estado = PanelEstado(
            self,
            self.controlador
        )

        #Creamos el selector de dificultad
        self.selector_dificultad = SelectorDificultad(
            self,
            self.controlador,
            self.panel_estado
        )

        #Creamos el panel del tablero
        self.panel_tablero = PanelTablero(
            self,
            self.controlador
        )

        #Creamos el presentador del juego
        self.presentador = PresentadorJuego(
            self.juego,
            self.panel_tablero,
            self.panel_estado,
            self
        )

        #Colocamos los componentes en la ventana
        self.selector_dificultad.pack(
            side="top",
            fill="x",
            padx=10,
            pady=5
        )

        self.panel_estado.pack(
            side="top",
            fill="x",
            padx=10,
            pady=5
        )

        self.panel_tablero.pack(
            side="top",
            expand=True,
            padx=10,
            pady=10
        )

        #Obtenemos la dificultad inicial
        dificultad_inicial = self.selector_dificultad.obtener_dificultad()

        #Guardamos la dificultad en el panel de estado
        self.panel_estado.establecer_dificultad(dificultad_inicial)

        #Iniciamos la primera partda
        self.controlador.nueva_partida(dificultad_inicial)