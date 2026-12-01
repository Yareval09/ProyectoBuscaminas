from src.modelo.colocacion.ColocacionAleatoria import ColocacionAleatoria
from src.modelo.tablero.ConstructorTablero import ConstructorTablero
from src.modelo.tablero.CasillasVacias import CasillasVacias
from src.modelo.juego.EvaluadorVictoria import EvaluadorVictoria
from src.modelo.tiempo.Temporizador import Temporizador
from src.modelo.juego.Juego import Juego

from src.controlador.ControladorJuego import ControladorJuego
from src.vista.VentanaPrincipal import VentanaPrincipal

def main():

    #Creamos la estrategia de colocacion de minas
    estrategia = ColocacionAleatoria()

    #Creamos el constructor del tablero
    constructor = ConstructorTablero(estrategia)

    #Creamos la expansion de casillas vacias
    expansion = CasillasVacias()

    #Creamos el temporizador
    temporizador = Temporizador()

    #Creamos el evaluador de victoria
    evaluador = EvaluadorVictoria()

    #Creamos el juego
    juego = Juego(
        constructor,
        expansion,
        temporizador,
        evaluador
    )

    #Creamos el controlador
    controlador = ControladorJuego(juego)

    #Creamos la ventana principal
    ventana = VentanaPrincipal(
        controlador,
        juego
    )

    #Iniciamos la aplicacion
    ventana.mainloop()

    #comprueba que ejecutamos directamente el archivo
if __name__ == "__main__":
    main()