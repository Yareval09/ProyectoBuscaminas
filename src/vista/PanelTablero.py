import tkinter as tk
from src.vista.Temas import obtener_tema


class PanelTablero(tk.Frame):
    """Panel encargado de dibujar el tablero y detectar los clics."""

    #Constructor
    def __init__(self, master, controlador):
        super().__init__(master)

        self.controlador = controlador
        self.botones = []
        self.filas = 0
        self.columnas = 0

        # Contenedor centrado para conservar los botones y ajustar su tamaño.
        self.tema = obtener_tema()
        self.tablero = None
        self.mostrar_minas = False
        self.habilitado = True
        self.modo_bandera = False

        self.contenedor = tk.Frame(
            self,
            bd=0,
            highlightthickness=0
        )

        self.contenedor.grid_propagate(False)

        self.bind(
            "<Configure>",
            self._ajustar_tamano
        )

        self.aplicar_tema(self.tema)

    #Método para actualizar visualmente el tablero
    def actualizar_tablero(self, tablero, mostrar_minas=False,
                           habilitado=True):

        self.tablero = tablero
        self.mostrar_minas = mostrar_minas
        self.habilitado = habilitado

        # If para cuando cambia el tamaño del tablero
        if (tablero.filas != self.filas or
                tablero.columnas != self.columnas):
            self._crear_botones(tablero.filas, tablero.columnas)

        # Recorremos el tablero y actualizamos
        for fila in range(tablero.filas):
            for columna in range(tablero.columnas):

                casilla = tablero.casilla(
                    self._coordenada(fila, columna)
                )

                boton = self.botones[fila][columna]

                texto = self._obtener_texto(
                    casilla, mostrar_minas
                )

                # Una casilla descubierta ya no necesita recibir clics.
                estado = "normal"
                if not habilitado or casilla.esta_descubierta:
                    estado = "disabled"

                # Colores de acuerdo con el estado de cada casilla.
                fondo, color = self._obtener_colores(
                    casilla, mostrar_minas
                )

                #Modifiamos el texto y estado del boton
                boton.config(
                    text=texto,
                    state=estado,
                    bg=fondo,
                    fg=color,
                    disabledforeground=color,
                    activebackground=self.tema["boton_hover"],
                    activeforeground=color
                )

    def _crear_botones(self, filas, columnas):
        """Crea los botones que representarán las casillas"""

        # Eliminamos los botones anteriores.
        for widget in self.contenedor.winfo_children():
            widget.destroy()

        # Limpiamos la configuracion de la cuadricula anterior.
        for fila in range(self.filas):
            self.contenedor.grid_rowconfigure(
                fila,
                weight=0,
                minsize=0,
                uniform=""
            )

        for columna in range(self.columnas):
            self.contenedor.grid_columnconfigure(
                columna,
                weight=0,
                minsize=0,
                uniform=""
            )

        self.botones = []
        self.filas = filas
        self.columnas = columnas

        #Ciclo que crea casillas.
        for fila in range(filas):

            fila_botones = []

            for columna in range(columnas):

                boton = tk.Button(
                    self.contenedor,
                    width=1,
                    height=1,
                    font=("Arial", 10, "bold"),
                    relief="flat",
                    bd=0,
                    highlightthickness=0,
                    padx=0,
                    pady=0,
                    command=lambda f=fila, c=columna:
                        self._clic_izquierdo(f, c)
                )

                # Clic derecho para colocar o quitar banderas.
                boton.bind(
                    "<Button-3>",
                    lambda evento, f=fila, c=columna:
                        self._clic_derecho(evento, f, c)
                )

                boton.grid(
                    row=fila,
                    column=columna,
                    sticky="nsew",
                    padx=2,
                    pady=2
                )

                fila_botones.append(boton)

            self.botones.append(fila_botones)

        # Para que las casillas se distribuyan uniformemente
        for fila in range(filas):
            self.contenedor.grid_rowconfigure(
                fila,
                weight=1,
                uniform="filas"
            )

        for columna in range(columnas):
            self.contenedor.grid_columnconfigure(
                columna,
                weight=1,
                uniform="columnas"
            )

        self._ajustar_tamano()

    def _obtener_texto(self, casilla, mostrar_minas):
        """Determina qué texto debe aparecer en una casilla."""

        # Mostrar todas las minas cuando se pierde.
        if mostrar_minas and casilla.tiene_mina:
            return "✹"

        # Casilla con bandera.
        if casilla.tiene_bandera:
            return "⚑"

        # Casilla cubierta.
        if not casilla.esta_descubierta:
            return ""

        # Casilla descubierta que contenía una mina.
        if casilla.tiene_mina:
            return "✹"

        # Casilla descubierta sin minas vecinas.
        if casilla.minas_vecinas == 0:
            return ""

        # Mostrar el número de minas vecinas.
        return str(casilla.minas_vecinas)

    def _clic_derecho(self, evento, fila, columna):
        """Comunica al controlador que se pulsó el botón derecho."""

        if self.habilitado:
            self.controlador.clic_derecho(fila, columna)

        # Evita que Tkinter procese el evento de manera adicional.
        return "break"

    def _coordenada(self, fila, columna):
        """Convierte los índices en una Coordenada del modelo."""

        from src.modelo.tablero.Coordenada import Coordenada

        return Coordenada(fila, columna)

    # Ajuste en pixeles para mantener casillas cuadradas en todos los niveles.
    def _ajustar_tamano(self, evento=None):
        if not self.filas or not self.columnas:
            return

        lado = min(
            48,
            (self.winfo_width() - 12) // self.columnas,
            (self.winfo_height() - 12) // self.filas
        )

        if lado < 5:
            return

        self.contenedor.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            width=lado * self.columnas,
            height=lado * self.filas
        )

        for fila in self.botones:
            for boton in fila:
                boton.config(
                    font=("Arial", -max(7, int(lado * 0.48)), "bold")
                )

    # Colores de la casilla
    def _obtener_colores(self, casilla, mostrar_minas):
        t = self.tema

        if casilla.tiene_mina and (
            mostrar_minas or casilla.esta_descubierta
        ):
            return t["fondo_mina"], t["mina"]

        if casilla.tiene_bandera:
            return t["casilla_cubierta"], t["bandera"]

        if not casilla.esta_descubierta:
            return t["casilla_cubierta"], t["texto"]

        return (
            t["casilla_descubierta"],
            t["numeros"].get(casilla.minas_vecinas, t["texto"])
        )

    # Aplicacion del tema sin crear botones nuevos
    def aplicar_tema(self, tema):
        self.tema = tema

        self.configure(
            bg=tema["fondo_ventana"]
        )

        self.contenedor.configure(
            bg=tema["fondo_ventana"]
        )

        if self.tablero is not None:
            self.actualizar_tablero(
                self.tablero,
                self.mostrar_minas,
                self.habilitado
            )

    # Seleccion del modo de juego
    def establecer_modo(self, bandera):
        self.modo_bandera = bandera

    def _clic_izquierdo(self, fila, columna):
        if not self.habilitado:
            return

        if self.modo_bandera:
            self.controlador.clic_derecho(fila, columna)
        else:
            self.controlador.clic_izquierdo(fila, columna)