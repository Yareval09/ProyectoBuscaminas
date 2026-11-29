from __future__ import annotations

from src.modelo.dificultad.ConfiguracionDificultad import ConfiguracionDificultad


class NivelesDificultad:
    """Catálogo de niveles de dificultad disponibles.

    Incluye por defecto los tres niveles del Buscaminas clásico:
        Facil   -> 9 x 9,   10 minas
        Medio   -> 16 x 16, 40 minas
        Dificil -> 16 x 30, 99 minas
    y permite registrar niveles personalizados.
    """

    # Nombres de los niveles por defecto (la vista debe usar estas constantes)
    FACIL = "Facil"
    MEDIO = "Medio"
    DIFICIL = "Dificil"

    def __init__(self) -> None:
        # Diccionario: nombre del nivel -> su configuración
        self._niveles = {}
        self._niveles[self.FACIL] = ConfiguracionDificultad(filas=9, columnas=9, minas=10, nombre=self.FACIL)
        self._niveles[self.MEDIO] = ConfiguracionDificultad(filas=16, columnas=16, minas=40, nombre=self.MEDIO)
        self._niveles[self.DIFICIL] = ConfiguracionDificultad(filas=16, columnas=30, minas=99, nombre=self.DIFICIL)

    def obtener(self, nombre: str) -> ConfiguracionDificultad:
        """Devuelve el nivel con ese nombre. Lanza ValueError si no existe."""
        if nombre in self._niveles:
            return self._niveles[nombre]
        raise ValueError(f"No hay nombre: {nombre}")

    def listar(self) -> list[ConfiguracionDificultad]:
        """Devuelve una lista nueva con todos los niveles disponibles."""
        return list(self._niveles.values())

    def registrar(self, configuracion: ConfiguracionDificultad) -> None:
        """Agrega un nivel personalizado. Lanza ValueError si el nombre ya existe."""
        # Se rechaza en vez de sobrescribir, para no reemplazar niveles por accidente
        if configuracion.nombre in self._niveles:
            raise ValueError(f"ya existe un nivel llamado: {configuracion.nombre}")
        self._niveles[configuracion.nombre] = configuracion