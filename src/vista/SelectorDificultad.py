import tkinter as tk

from src.modelo.dificultad.NivelesDificultad import NivelesDificultad


class SelectorDificultad(tk.Frame):

    #COnstructor
    def __init__(self, master, controlador, panel_estado):
        super().__init__(master)

        self.controlador = controlador
        self.panel_estado = panel_estado
        self.niveles = NivelesDificultad()
    

        #Creamos etiqueta de dificultad
        self.etiqueta = tk.Label(
            self,
            text="Dificultad:",
            font=("Arial", 12)
        )

        #Creamos variable para guardar la seleccion
        self.seleccion = tk.StringVar(value=NivelesDificultad.FACIL)

        #Creamos el menu desplegable
        self.menu = tk.OptionMenu(
            self,
            self.seleccion,
            *[nivel.nombre for nivel in self.niveles.listar()],
            command=self._cambiar_dificultad
        )

        #Colocamos los elementos
        self.etiqueta.pack(side="left", padx=5, pady=5)
        self.menu.pack(side="left", padx=5, pady=5)

    #Metodo para cambiar dificultad
    def _cambiar_dificultad(self, nombre):
        dificultad = self.niveles.obtener(nombre)

        self.panel_estado.establecer_dificultad(dificultad)

        self.controlador.nueva_partida(dificultad)


    #Metodo para obtener dificultad seleccionada
    def obtener_dificultad(self):
        nombre = self.seleccion.get()
        return self.niveles.obtener(nombre)