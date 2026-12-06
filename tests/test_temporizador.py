import time
import unittest

from src.modelo.tiempo.Temporizador import Temporizador


class PruebasTemporizador(unittest.TestCase):

    def setUp(self):
        self.temporizador = Temporizador()

    def tearDown(self):
        self.temporizador.detener()

    def test_empieza_en_cero(self):
        self.assertEqual(self.temporizador.obtener_tiempo(), 0)

    def test_no_cuenta_antes_de_iniciar(self):
        time.sleep(1.5)
        self.assertEqual(self.temporizador.obtener_tiempo(), 0)

    def test_cuenta_segundos(self):
        self.temporizador.iniciar()
        time.sleep(1.5)
        self.assertEqual(self.temporizador.obtener_tiempo(), 1)

    def test_detener_conserva_el_tiempo(self):
        self.temporizador.iniciar()
        time.sleep(1.5)
        self.temporizador.detener()
        time.sleep(1.2)
        self.assertEqual(self.temporizador.obtener_tiempo(), 1)

    def test_iniciar_dos_veces_no_cuenta_doble(self):
        self.temporizador.iniciar()
        self.temporizador.iniciar()
        time.sleep(1.5)
        self.assertEqual(self.temporizador.obtener_tiempo(), 1)

    def test_reiniciar_vuelve_a_cero_y_detiene(self):
        self.temporizador.iniciar()
        time.sleep(1.5)
        self.temporizador.reiniciar()
        self.assertEqual(self.temporizador.obtener_tiempo(), 0)
        time.sleep(1.2)
        self.assertEqual(self.temporizador.obtener_tiempo(), 0)


if __name__ == "__main__":
    unittest.main()
