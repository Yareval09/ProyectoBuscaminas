# Buscaminas

## Requisitos

- **Python 3.10 o superior.**
- **Tkinter**, la biblioteca gráfica de Python. Viene incluida en los instaladores de Python para Windows y macOS; en Linux hay que instalarla aparte (ver más abajo).

El proyecto no usa bibliotecas externas, así que **no hay que instalar nada con `pip`**.

### Comprobar que todo está listo

Para ver la versión de Python:

```
python --version
```

Para comprobar que Tkinter funciona (debe abrirse una ventana pequeña de prueba):

```
python -m tkinter
```

En macOS y Linux, si `python` no existe, usa `python3` en lugar de `python`. En Windows también puede funcionar `py`.

### Instalar Tkinter en Linux

Si el comando anterior da un error como `No module named 'tkinter'`, instala el paquete según tu distribución:

| Distribución | Comando |
|---|---|
| Ubuntu / Debian | `sudo apt install python3-tk` |
| Fedora | `sudo dnf install python3-tkinter` |
| Arch Linux | `sudo pacman -S tk` |

En macOS, si Python se instaló con Homebrew: `brew install python-tk`.

## Cómo ejecutar el programa

1. Descarga o clona el proyecto y abre una terminal.
2. Entra a la carpeta raíz del proyecto, la que contiene la carpeta `src`:

   ```
   cd ProyectoBuscaminas
   ```

3. Ejecuta el juego desde esa carpeta:

   ```
   python -m src.Main
   ```

   (En macOS y Linux, si es necesario: `python3 -m src.Main`.)

> **Importante:** el comando debe ejecutarse desde la carpeta raíz, no desde dentro de `src`. Si no, Python no encuentra los módulos y aparece el error `No module named 'src'`.

## Ejecutar las pruebas

Desde la carpeta raíz del proyecto, ejecuta:

```bash
python -m unittest discover -s tests -v
```

Las pruebas utilizan únicamente `unittest`, incluido en Python, y una estrategia de colocación determinista para que los resultados no dependan del azar.

## Cómo se juega

| Acción | Qué hace |
|---|---|
| **Clic izquierdo** en una casilla | La descubre. Si no tiene minas alrededor, se descubren automáticamente las casillas vecinas vacías |
| **Clic derecho** en una casilla | Pone o quita una bandera |
| **Menú "Dificultad"** | Cambia el nivel e inicia una partida nueva |
| **Botón "Reiniciar"** | Empieza una partida nueva con la dificultad actual |


## Estructura del proyecto

```
ProyectoBuscaminas/
├── src/
│   ├── Main.py          Punto de arranque: crea las piezas y las conecta
│   ├── modelo/          Motor del juego (no depende de la interfaz)
│   │   ├── tablero/     Coordenadas, casillas, tablero y expansión de casillas vacías
│   │   ├── juego/       Partida: estados, reglas de victoria y fachada del motor
│   │   ├── dificultad/  Niveles de dificultad y su configuración
│   │   ├── colocacion/  Estrategias para colocar las minas
│   │   ├── tiempo/      Temporizador
│   │   └── eventos/     Eventos del juego y observadores
│   ├── controlador/     Traduce las acciones del usuario en llamadas al motor
│   └── vista/           Interfaz gráfica (Tkinter)
└── README.md
```

## Diseño

- **Modelo:** `modelo/` contiene toda la lógica del juego y no importa nada de la interfaz, por lo que se puede probar sin abrir una ventana.
- **Vista:** `vista/` dibuja el tablero y captura los clics. No decide reglas del juego.
- **Controlador:** `controlador/` recibe las acciones de la vista y se las pasa al motor.
- **Patrones de diseño usados:**
  - *Strategy*, para la forma de colocar las minas: se pueden añadir otras estrategias sin modificar el motor.
  - *Observer*, para que el motor avise a la interfaz de los cambios sin conocerla.
  - *State*, para los estados de una casilla (cubierta, descubierta y con bandera) y de la partida.
  - *Builder*, para armar el tablero con sus minas y los números de cada casilla.
  - *Facade*, con `Juego` como punto de entrada único al motor.

