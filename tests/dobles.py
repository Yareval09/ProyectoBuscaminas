"""Dobles de prueba: piezas falsas que reemplazan a las reales para que las pruebas
sean rapidas y predecibles (sin hilos ni esperas)."""

from src.modelo.eventos.Observador import Observador


class TemporizadorFalso:
    """Imita al Temporizador sin hilos: solo anota que metodos se llamaron."""

    def __init__(self):
        self.llamadas = []
        self.tiempo = 0

    def iniciar(self):
        self.llamadas.append("iniciar")

    def detener(self):
        self.llamadas.append("detener")

    def reiniciar(self):
        self.llamadas.append("reiniciar")

    def obtener_tiempo(self):
        return self.tiempo


class ObservadorEspia(Observador):
    """Observador que guarda, en orden, los eventos que recibe."""

    def __init__(self):
        self.eventos = []

    def actualizar(self, evento):
        self.eventos.append(evento)
