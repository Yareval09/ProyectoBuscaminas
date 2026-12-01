import tkinter as tk


class PanelEstado(tk.Frame):

    #Constructor
    def __init__(self, master, controlador):
        super().__init__(master)

        self.controlador = controlador
        self.dificultad_actual = None

        #Creamos la etiqueta de tiempo
        self.tiempo = tk.Label(
            self,
            text="Tiempo: 0",
            font=("Arial", 12)
        )
        #La etiqueta de minas
        self.minas = tk.Label(
            self,
            text="Minas: 0",
            font=("Arial", 12)
        )
        #Creamos un boron de reinicio.
        self.boton_reiniciar = tk.Button(
            self,
            text="Reiniciar",
            command=self._reiniciar
        )

        #Creamos etiqueta de estado
        self.estado = tk.Label(
            self,
            text="Estado: Sin iniciar",
            font=("Arial", 12)
        )

        #Colocamos los elementos en el PanelEstado
        self.tiempo.pack(side="left", padx=10, pady=5)
        self.minas.pack(side="left", padx=10, pady=5)
        self.boton_reiniciar.pack(side="right", padx=10, pady=5)
        self.estado.pack(side="left", padx=10, pady=5)


    #Método para reiniciar
    def _reiniciar(self):
        self.controlador.nueva_partida(
            self.dificultad_actual
        )

    #Método para recibir y guardar difuicultad.
    def establecer_dificultad(self, dificultad):
        self.dificultad_actual = dificultad

    #Método para actualizar estado
    def actualizar_estado(self, estado, tiempo, minas_restantes):
        #Con config modificamos una etiqueta ya existente.
        self.tiempo.config(
            text=f"Tiempo: {tiempo}"
        )

        self.minas.config(
            text=f"Minas: {minas_restantes}"
        )

        #Sustituimos "_" y convertimos primera letra en mayuscula
        texto_estado = estado.value.replace("_", " ").capitalize()

        self.estado.config(
            text=f"Estado: {texto_estado}"
        )