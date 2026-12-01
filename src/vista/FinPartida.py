import tkinter as tk


class FinPartida:
    #Constructor
    def __init__(self, master):
        self.master = master


    #Metodo para mostrar el resultado
    def mostrar(self, victoria, tiempo):
        ventana = tk.Toplevel(self.master)
        ventana.title("Fin de la partida")
        ventana.resizable(False, False)
        
        #Verificamos si gano o perdio
        if victoria:
            mensaje = "¡Felicidades! Has ganado."
        else:
            mensaje = "¡Has perdido! Intentalo de nuevo."

        #Creamos etiqueta con el resultado
        tk.Label(
            ventana,
            text=mensaje,
            font=("Arial", 14, "bold")
        ).pack(padx=20, pady=15)

        #Mostramos el tiempo final
        tk.Label(
            ventana,
            text=f"Tiempo: {tiempo} segundos",
            font=("Arial", 12)
        ).pack(padx=20, pady=5)

        #Boton para cerrar ventana
        tk.Button(
            ventana,
            text="Aceptar",
            command=ventana.destroy
        ).pack(pady=10)