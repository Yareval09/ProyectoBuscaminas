import tkinter as tk
from src.vista.Temas import obtener_tema


class PanelEstado(tk.Frame):

    #Constructor
    def __init__(self, master, controlador, barra_reinicio=None):
        super().__init__(master)

        self.controlador = controlador
        self.dificultad_actual = None

        # Tarjetas para separar los indicadores sin reemplazar las etiquetas originales.
        self.tema = obtener_tema()
        self.estado_actual = None
        self.tarjetas = [tk.Frame(self) for _ in range(3)]
        self.etiquetas = []

        self.barra_reinicio = (
            barra_reinicio
            if barra_reinicio is not None
            else self
        )

        #Creamos la etiqueta de tiempo
        self.tiempo = tk.Label(
            self.tarjetas[2],
            text="00:00",
            font=("Arial", 20, "bold")
        )

        #La etiqueta de minas
        self.minas = tk.Label(
            self.tarjetas[0],
            text="00",
            font=("Arial", 20, "bold")
        )

        #Creamos un boron de reinicio.
        self.boton_reiniciar = tk.Button(
            self.barra_reinicio,
            text="Reiniciar",
            command=self._reiniciar
        )

        #Creamos etiqueta de estado
        self.estado = tk.Label(
            self.tarjetas[1],
            text="Sin iniciar",
            font=("Arial", 20, "bold")
        )

        #Colocamos los elementos en el PanelEstado
        for columna, (tarjeta, dato, nombre) in enumerate(zip(
            self.tarjetas,
            (self.minas, self.estado, self.tiempo),
            ("Minas restantes", "Estado", "Tiempo")
        )):

            dato.pack(pady=(10, 2))

            etiqueta = tk.Label(
                tarjeta,
                text=nombre,
                font=("Arial", 10)
            )

            etiqueta.pack(pady=(0, 10))

            self.etiquetas.append(etiqueta)

            tarjeta.grid(
                row=0,
                column=columna,
                sticky="nsew",
                padx=4
            )

            self.grid_columnconfigure(
                columna,
                weight=1,
                uniform="tarjetas"
            )

        if self.barra_reinicio is self:
            self.boton_reiniciar.grid(
                row=0,
                column=3,
                padx=10,
                pady=5
            )
        else:
            self.boton_reiniciar.pack(side="right")

        self.aplicar_tema(self.tema)

    #Método para reiniciar
    def _reiniciar(self):
        if self.dificultad_actual is not None:
            self.controlador.nueva_partida(
                self.dificultad_actual
            )

    #Método para recibir y guardar difuicultad.
    def establecer_dificultad(self, dificultad):
        self.dificultad_actual = dificultad

    #Método para actualizar estado
    def actualizar_estado(self, estado, tiempo, minas_restantes):

        # Formato del temporizador
        minutos, segundos = divmod(tiempo, 60)

        #Con config modificamos una etiqueta ya existente.
        self.tiempo.config(
            text=f"{minutos:02d}:{segundos:02d}"
        )

        self.minas.config(
            text=str(minas_restantes)
        )

        #Sustituimos "_" y convertimos primera letra en mayuscula
        texto_estado = estado.value.replace("_", " ").capitalize()

        # Mensajes personalizados para conservar la apariencia actual.
        self.estado_actual = estado.value

        self.estado.config(
            text={
                "en_curso": "Jugando",
                "ganada": "¡Ganaste!",
                "perdida": "Perdiste"
            }.get(estado.value, texto_estado)
        )

        self._color_estado()

    # Aplicacion de los colores del tema
    def aplicar_tema(self, tema):
        self.tema = tema

        self.configure(
            bg=tema["fondo_ventana"]
        )

        for tarjeta, etiqueta, dato in zip(
            self.tarjetas,
            self.etiquetas,
            (self.minas, self.estado, self.tiempo)
        ):
            tarjeta.configure(
                bg=tema["fondo_panel"]
            )

            etiqueta.configure(
                bg=tema["fondo_panel"],
                fg=tema["texto_secundario"]
            )

            dato.configure(
                bg=tema["fondo_panel"],
                fg=tema["texto"]
            )

        self.boton_reiniciar.configure(
            bg=tema["boton"],
            fg=tema["texto"],
            activebackground=tema["boton_hover"],
            activeforeground=tema["texto"],
            relief="flat",
            bd=0
        )

        self._color_estado()

    # Color del estado de la partida
    def _color_estado(self):
        color = {
            "ganada": "victoria",
            "perdida": "derrota"
        }.get(self.estado_actual, "acento")

        self.estado.configure(
            fg=self.tema[color]
        )