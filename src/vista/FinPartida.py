import tkinter as tk


class FinPartida:

    #Constructor
    def __init__(self, master):
        self.master = master


    #Metodo para mostrar el resultado
    def mostrar(self, victoria, tiempo):

        # Colores del tema seleccionado para la ventana original.
        tema = self.master.tema_actual

        ventana = tk.Toplevel(self.master)
        ventana.title("Fin de la partida")
        ventana.resizable(False, False)

        ventana.configure(
            bg=tema["fondo_panel"]
        )

        ventana.transient(self.master)

        #Verificamos si gano o perdio
        if victoria:
            mensaje = "¡Felicidades! Has ganado."
        else:
            mensaje = "¡Has perdido! Intentalo de nuevo."

        #Creamos etiqueta con el resultado
        tk.Label(
            ventana,
            text=mensaje,
            font=("Arial", 24, "bold"),
            bg=tema["fondo_panel"],
            fg=tema["victoria" if victoria else "derrota"]
        ).pack(padx=20, pady=15)

        # Formato del temporizador
        minutos, segundos = divmod(tiempo, 60)

        #Mostramos el tiempo final
        tk.Label(
            ventana,
            text=f"Tiempo: {minutos:02d}:{segundos:02d}",
            font=("Arial", 12),
            bg=tema["fondo_panel"],
            fg=tema["texto"]
        ).pack(padx=20, pady=5)

        #Boton para cerrar ventana
        tk.Button(
            ventana,
            text="Aceptar",
            command=ventana.destroy,
            bg=tema["boton"],
            fg=tema["texto"],
            activebackground=tema["boton_hover"],
            activeforeground=tema["texto"],
            relief="flat",
            padx=20,
            pady=7
        ).pack(pady=10)

        # Bloqueo temporal de la ventana principal
        ventana.grab_set()