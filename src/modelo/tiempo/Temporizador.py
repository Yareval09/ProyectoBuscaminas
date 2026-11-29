import threading


class Temporizador:
    """Cuenta los segundos transcurridos en un hilo secundario.

    Limitación conocida: si se reinicia justo mientras el hilo está sumando,
    podría sumar 1 de más. En el juego no ocurre, porque el temporizador solo
    se reinicia entre partidas.
    """

    def __init__(self) -> None:
        self._segundos = 0
        self._parar = threading.Event()  # bandera para pedirle al hilo que se detenga
        self._hilo = None

    def _contar(self) -> None:
        """Trabajo del hilo: suma 1 cada segundo hasta que se pida detenerse."""
        # wait(1) espera un segundo; devuelve True si antes se llamó a detener()
        while not self._parar.wait(1):
            self._segundos += 1

    def iniciar(self) -> None:
        """Empieza a contar. Si ya está contando, no hace nada (evita dos hilos)."""
        if self._hilo and self._hilo.is_alive():
            return
        self._parar.clear()
        # daemon=True: el hilo no impide cerrar el programa
        self._hilo = threading.Thread(target=self._contar, daemon=True)
        self._hilo.start()

    def detener(self) -> None:
        """Deja de contar y conserva el tiempo transcurrido."""
        self._parar.set()

    def reiniciar(self) -> None:
        """Pone el tiempo en 0 y lo deja detenido."""
        self._segundos = 0
        self._parar.set()

    def obtener_tiempo(self) -> int:
        """Devuelve los segundos contados."""
        return self._segundos