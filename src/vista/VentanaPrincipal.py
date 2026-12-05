import tkinter as tk
from src.vista.PanelTablero import PanelTablero
from src.vista.PanelEstado import PanelEstado
from src.vista.SelectorDificultad import SelectorDificultad
from src.vista.PresentadorJuego import PresentadorJuego

from src.vista.Temas import obtener_tema, listar_temas, TEMA_PREDETERMINADO


class VentanaPrincipal(tk.Tk):

    #Constructor
    def __init__(self, controlador, juego):
        super().__init__()

        self.controlador = controlador
        self.juego = juego

        # Tema inicial
        self.tema_actual = obtener_tema()

        #Configuramos la ventana principal
        self.title("Buscaminas")
        self.geometry("900x650")
        self.resizable(True, True)

        self.minsize(640, 480)

        # Barra superior (Titulo y boton de reinicio)
        self.barra = tk.Frame(self)
        self.barra.pack(fill="x", padx=20, pady=(14, 6))
        self.titulo = tk.Label(self.barra, text="Buscaminas", font=("Arial", 24, "bold"))
        self.titulo.pack(side="left")
        self.opciones = tk.Frame(self)
        self.opciones.pack(fill="x", padx=20, pady=4)

        #Creamos el panel de estado
        self.panel_estado = PanelEstado(
            self,
            self.controlador,
            barra_reinicio=self.barra
        )
        self.boton_reiniciar = self.panel_estado.boton_reiniciar

        #Creamos el selector de dificultad
        self.selector_dificultad = SelectorDificultad(
            self.opciones,
            self.controlador,
            self.panel_estado
        )

        # Selector de tema
        self.nombre_tema = tk.StringVar(value=TEMA_PREDETERMINADO)
        self.selector_tema = tk.OptionMenu(self.opciones, self.nombre_tema,
                                         *listar_temas(), command=self.cambiar_tema)
        self.selector_tema.pack(side="right")
        self.etiqueta_tema = tk.Label(self.opciones, text="Tema:")
        self.etiqueta_tema.pack(side="right", padx=6)

        #Creamos el panel del tablero
        self.panel_tablero = PanelTablero(
            self,
            self.controlador
        )

        # Elige la accion del clic izquierdo
        self.modos = tk.Frame(self)
        self.boton_descubrir = tk.Button(self.modos, text="Descubrir", command=lambda: self._cambiar_modo(False))
        self.boton_bandera = tk.Button(self.modos, text="Bandera", command=lambda: self._cambiar_modo(True))
        self.boton_descubrir.pack(side="left", fill="x", expand=True, padx=4)
        self.boton_bandera.pack(side="left", fill="x", expand=True, padx=4)

        #Creamos el presentador del juego
        self.presentador = PresentadorJuego(
            self.juego,
            self.panel_tablero,
            self.panel_estado,
            self
        )

        #Colocamos los componentes en la ventana
        self.selector_dificultad.pack(side="left")
        self.panel_estado.pack(side="top", fill="x", padx=16, pady=8)
        self.modos.pack(side="bottom", fill="x", padx=20, pady=(4, 14))
        self.panel_tablero.pack(side="top", fill="both", expand=True, padx=16, pady=4)

        # Aplica los colores
        self.aplicar_tema()

        #Obtenemos la dificultad inicial
        dificultad_inicial = self.selector_dificultad.obtener_dificultad()

        #Guardamos la dificultad en el panel de estado
        self.panel_estado.establecer_dificultad(dificultad_inicial)

        #Iniciamos la primera partda
        self.controlador.nueva_partida(dificultad_inicial)

    # Selecciona el tema
    def cambiar_tema(self, nombre):
        self.tema_actual = obtener_tema(nombre)
        self.nombre_tema.set(nombre)
        self.aplicar_tema()

    def aplicar_tema(self):
        t = self.tema_actual
        for componente in (self, self.barra, self.opciones, self.modos):
            componente.configure(bg=t["fondo_ventana"])
        for etiqueta in (self.titulo, self.etiqueta_tema):
            etiqueta.configure(bg=t["fondo_ventana"], fg=t["texto"])
        for boton in (self.boton_reiniciar, self.selector_tema, self.boton_descubrir, self.boton_bandera):
            boton.configure(bg=t["boton"], fg=t["texto"], activebackground=t["boton_hover"],
                            activeforeground=t["texto"], relief="flat", bd=0, padx=12, pady=8, highlightthickness=0)
        self.selector_tema["menu"].configure(bg=t["fondo_panel"], fg=t["texto"], activebackground=t["boton_hover"], activeforeground=t["texto"])
        self.panel_estado.aplicar_tema(t)
        self.selector_dificultad.aplicar_tema(t)
        self.panel_tablero.aplicar_tema(t)
        self._cambiar_modo(self.panel_tablero.modo_bandera)

    # El modo del clic izquierdo
    def _cambiar_modo(self, bandera):
        self.panel_tablero.establecer_modo(bandera)
        t = self.tema_actual
        for boton, seleccionado in ((self.boton_descubrir, not bandera), (self.boton_bandera, bandera)):
            boton.configure(bg=t["acento"] if seleccionado else t["boton"],
                            fg=t["fondo_ventana"] if seleccionado and self.nombre_tema.get() != "pastel" else ("#FFFFFF" if seleccionado else t["texto"]))
