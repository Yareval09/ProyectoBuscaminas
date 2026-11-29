from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ConfiguracionDificultad:
    """Describe un nivel de dificultad: tamaño del tablero y cantidad de minas.

    Es inmutable (frozen=True): una vez creada no se puede modificar, así que
    un nivel no puede cambiar a mitad de una partida.
    """

    filas: int
    columnas: int
    minas: int
    nombre: str

    def __post_init__(self) -> None:
        """Valida los datos justo después de crear la configuración."""
        # Filas, columnas y minas deben ser enteros (los booleanos no cuentan) y al menos 1
        for campo, valor in (("filas", self.filas), ("columnas", self.columnas), ("minas", self.minas)):
            if not isinstance(valor, int) or isinstance(valor, bool):
                raise TypeError(f"{campo} debe ser un entero, no {type(valor).__name__}")
            if valor < 1:
                raise ValueError(f"{campo} no puede ser menor a 1: {valor}")

        # El nombre debe ser texto y no puede estar vacío
        if not isinstance(self.nombre, str):
            raise TypeError(f"nombre debe ser una cadena de texto, no {type(self.nombre).__name__}")
        if not self.nombre.strip():
            raise ValueError("El nombre de la dificultad no puede estar vacío.")

        # Si hubiera una mina en cada casilla no habría forma de ganar
        if self.minas >= self.filas * self.columnas:
            raise ValueError(
                f"El número de minas ({self.minas}) debe ser menor que el número de casillas "
                f"({self.filas * self.columnas})"
            )