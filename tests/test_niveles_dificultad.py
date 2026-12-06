import unittest

from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad
from src.modelo.dificultad.NivelesDificultad import NivelesDificultad


class PruebasNivelesDificultad(unittest.TestCase):

    def setUp(self):
        self.niveles = NivelesDificultad()

    def test_listar_devuelve_los_tres_niveles(self):
        nombres = [n.nombre for n in self.niveles.listar()]
        self.assertEqual(sorted(nombres), sorted(["Facil", "Medio", "Dificil"]))

    def test_obtener_facil(self):
        c = self.niveles.obtener(NivelesDificultad.FACIL)
        self.assertEqual((c.filas, c.columnas, c.minas), (9, 9, 10))

    def test_obtener_medio(self):
        c = self.niveles.obtener(NivelesDificultad.MEDIO)
        self.assertEqual((c.filas, c.columnas, c.minas), (16, 16, 40))

    def test_obtener_dificil(self):
        c = self.niveles.obtener(NivelesDificultad.DIFICIL)
        self.assertEqual((c.filas, c.columnas, c.minas), (16, 30, 99))

    def test_obtener_inexistente_lanza_error(self):
        with self.assertRaises(ValueError):
            self.niveles.obtener("Inexistente")

    def test_registrar_nivel_nuevo(self):
        mini = ConfiguracionDificultad(filas=5, columnas=5, minas=3, nombre="Mini")
        self.niveles.registrar(mini)
        self.assertEqual(self.niveles.obtener("Mini"), mini)
        self.assertEqual(len(self.niveles.listar()), 4)

    def test_registrar_nombre_repetido_lanza_error(self):
        repetido = ConfiguracionDificultad(filas=5, columnas=5, minas=3, nombre="Facil")
        with self.assertRaises(ValueError):
            self.niveles.registrar(repetido)

    def test_registrar_repetido_no_modifica_el_original(self):
        repetido = ConfiguracionDificultad(filas=5, columnas=5, minas=3, nombre="Facil")
        try:
            self.niveles.registrar(repetido)
        except ValueError:
            pass
        self.assertEqual(self.niveles.obtener("Facil").filas, 9)

    def test_listar_devuelve_una_copia(self):
        lista = self.niveles.listar()
        lista.clear()
        self.assertEqual(len(self.niveles.listar()), 3)


if __name__ == "__main__":
    unittest.main()
