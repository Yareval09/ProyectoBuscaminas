
import tkinter as tk


class PanelTablero(tk.Frame):
    """Panel encargado de dibujar el tablero y detectar los clics."""

    #Constructor
    def __init__(self, master, controlador):
        super().__init__(master)

        self.controlador = controlador
        self.botones = []
        self.filas = 0
        self.columnas = 0

    #Método para actualizar visualmente el tablero
    def actualizar_tablero(self, tablero, mostrar_minas=False,
                           habilitado=True):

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

                #Modifiamos el texto y estado del boton
                boton.config(
                    text=texto,
                    state=estado
                )

    def _crear_botones(self, filas, columnas):
        """Crea los botones que representarán las casillas"""

        # Eliminamos los botones anteriores.
        for widget in self.winfo_children():
            widget.destroy()

        self.botones = []
        self.filas = filas
        self.columnas = columnas

        #Ciclo que crea casillas.
        for fila in range(filas):

            fila_botones = []

            for columna in range(columnas):

                boton = tk.Button(
                    self,
                    width=3,
                    height=1,
                    font=("Arial", 10, "bold"),
                    command=lambda f=fila, c=columna:
                        self.controlador.clic_izquierdo(f, c)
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
                    sticky="nsew"
                )

                fila_botones.append(boton)

            self.botones.append(fila_botones)

        # Para que las casillas se distribuyan uniformemente
        for fila in range(filas):
            self.grid_rowconfigure(fila, weight=1)

        for columna in range(columnas):
            self.grid_columnconfigure(columna, weight=1)

    def _obtener_texto(self, casilla, mostrar_minas):
        """Determina qué texto debe aparecer en una casilla."""

        # Mostrar todas las minas cuando se pierde.
        if mostrar_minas and casilla.tiene_mina:
            return "M"

        # Casilla con bandera.
        if casilla.tiene_bandera:
            return "F"

        # Casilla cubierta.
        if not casilla.esta_descubierta:
            return ""

        # Casilla descubierta que contenía una mina.
        if casilla.tiene_mina:
            return "M"

        # Casilla descubierta sin minas vecinas.
        if casilla.minas_vecinas == 0:
            return ""

        # Mostrar el número de minas vecinas.
        return str(casilla.minas_vecinas)

    def _clic_derecho(self, evento, fila, columna):
        """Comunica al controlador que se pulsó el botón derecho."""

        self.controlador.clic_derecho(fila, columna)

        # Evita que Tkinter procese el evento de manera adicional.
        return "break"

    def _coordenada(self, fila, columna):
        """Convierte los índices en una Coordenada del modelo."""

        from src.modelo.tablero.Coordenada import Coordenada

        return Coordenada(fila, columna)
