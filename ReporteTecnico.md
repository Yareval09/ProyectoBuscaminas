## 1. Definición del problema

El proyecto consiste en desarrollar una versión del juego Buscaminas utilizando Python que cuente con interfaz gráfica. El programa recibe como entradas la dificultad seleccionada por el usuario y las acciones que se realizan sobre el tablero, las cuales son mediante clicks descubrir casillas y colocar minas.

A partir de estas entradas, el se genera un tablero con dimensiones y cantidad de minas que dependen en su totalidad de la dificultad seleccionada. Durante la partida, procesa las acciones del usuario, descubre casillas, permite colocar o retirar banderas y comprueba las condiciones de victoria o derrota.

Como resultado, el programa muestra gráficamente el estado actualizado del tablero, la cantidad de minas restantes, el tiempo transcurrido y, al finalizar la partida, un mensaje que indica si el usuario ganó o perdió, ofreciendo la posibilidad de iniciar una nueva partida.


## 2. Arsenal

Como lenguaje de programación se eligió Python como lenguaje de programación debido a que permite implementar la lógica del juego mediante programación orientada a objetos, facilitando la separación de responsabilidades y la organización del código en diferentes módulos. Además de ser un lenguaje que puede ser denominado como "simple" refiriendonos a su facilidad de lectura. También se considero que cuenta con uan gran cantidad de librerias. Es un lenguaje que también se eligio por el tema de aprendizaje ya que es un lenguaje que no se había utilizado tanto, como por ejemplo java, entre los integrantes del equipo.

Para la interfaz gráfica se utilizó Tkinter, una biblioteca incluida en Python que permite construir ventanas, botones, etiquetas y otros elementos visuales, además de gestionar los eventos generados por las interacciones del usuario. La elección de esta biblioteca fue más que nada porque es aquella que ya venía por defecto incluída con la instalación de Python.


## 3. Análisis del Problema
### Supuestos
1. Se tendrán 3 niveles de dificultad que determinan tamaño del tablero y cantidad de minas.
Fácil (9 filas x 9 columnas) con 10 minas
Medio (16 filas x 16 columnas) con 40 minas
Dficil (16 filas x 30columnas) con 99 minas

2. Las minas se colocan aleatoriamente

3. El usuario esta limitado a seleccionar un nivel de dificultad por partida. También a poder hacer click izquierdo para destapar una casilla o click derecho para colocar una bandera. En caso de abrir una mina o descubrir todas las casillas sin activar ninguna mina una pantalla de derrota o victoria será mostrada. Posteriormente puedes inciar una nueva partida.

4. El usuario podra ver cuantas minas restan y el tiempo que transcurre en todo momento durante la partida.

### Casos límite
1. Las casillas en orillas y esquinas deberán tener en cuenta que las casillas vecinas deben estar en el limite del tablero.

2. El seleccionar una casilla sin mina esta deberá mostrarse, y en caso de que tenga vecinos en la misma condición deberá expandirse hasta el limite donde las casillas vuelvan a tener número, es decir, que estas tengan minas vecinas.

3. La interacción con una casilla esta limitada a poner y quitar banderas o descubrir la casilla.

4. Una vez terminada la partida, ya sea victoria o derrota, no puedes hacer nada para modificar el estado de la partida, la única opción disponible es iniciar una nueva partida.


### Requisitos funcionales
1. Seleccionar una dificultad debe cambiar el tamaño del tablero y la cantidad de minas.

2. Deberá haber un panel que muestre tiempo, el estado, minas restantes y un botón para seleccionar dificultad

3. Click izquierdo debe descubrir casillas

4. Click derecho debe colocar o quitar banderas

5. Al descubrir una casilla, siempre y cuando no sea mina, mostrará el número de minas vecinas.

6. Si descubres una casilla vacía, y hay más casillas vacías como vecinas, automaticamente deben descubrirse.

7. Casillas descubiertas no se vuelven a descubrir.

8. A partir de la primera casilla descubierta, corre el tiempo.

9. Descubrir una mina termina la partida.

10. Si todas las casillas sin mina son descubiertas termina la partida.

11. Terminada la partida el tablero no acepta clicks

12. Ya sea victoria o derrota, surge una ventana que indica si ganaste o perdiste, el tiempo transcurrido y un botón para aceptar, que al ser presionado destruye la ventana, dejando como única opción reiniciar la partida.

### Requisitos no funcionales.
1. La interfaz debe ser sencilla.
2. El codigo tiene una organización clasificada en controlador, modelo y vista.
3. La lógica del juego se separa de la interfaz gráfica.
4. El programa juego respeta las reglas del buscaminas


## 4. Patrones de diseño
### Observer
Uno de los requisitos que tiene nuestro proyecto es que el motor (modelo) no debe depender de la interfaz , es decir, que no podiamos hacer que la clase Juego actualizará por si misma los componentes visuales como PanelTablero, PanelEstado y FinPartida. Pare resolver el querer comunicar los cambios que ocurren durante una partida con la interfaz gráfica se implemento el patrón Observer.
El motivo de elegir este patrón fue debido a que el proyecto lo planteo como una sugerencia y viendo el requisito minimo fue bastante fácil tomar la decisión de implementarlo.

La aplicación se ve en tres clases. 

Iniciemos por la clase que define la interfaz que deben cumplir aquellos objetos que quieran recibir notificaciones, donde vemos que el método obligatorio es:


```python
def actualizar(self, evento: EventoJuego) -> None:
        pass
```

Posteriormete observamos el lado que envía las notificaciones, la clase `Juego`. Esta importa la clase observador. En su constructor creará una lista vacía donde se guardarán las referencias a los objetos que quierán recibir notificaciones.

Posteriormente guardamos un objeto en la lista de observadores siempre y cuando cumpla con la interfaz Observador con el método `agregar_observador()`


```python
def agregar_observador(self, observador: Observador) -> None:
    if observador not in self.observadores:
        self.observadores.append(observador)
```


Usando este método guardamos una referencia al objeto `presentador`, que hace referencia a la clase `PresentadorJuego`.

El método `notificar_Observadores()` recibirá un evento y llamará al método actualizar de cada observador.


```python
def notificar_observadores(self, evento: EventoJuego) -> None:
    for observador in self.observadores.copy():
        observador.actualizar(evento)
```


Estos eventos están definidos en la clase `EventoJuego` y son aquellos que `Juego` puede comunicar.


Finalmente llegando a la parte que recibe, esta es `PresentadorJuego`, la cual hereda de Observador, por lo que esta obligada a implementar el método `actualizar()`.

En su constructor encontramos:


```python
self.juego.agregar_observador(self)
```


Lo cual guarda al `PresentadorJuego` en la lista de observadores.

Es decir que cuando se ejecute `notificar_observadores` en `Juego` este recibirá las notificaciones y se ejecutara el método `actualizar()`, lo que actualizará los elementos visuales.

En otras palabras PresentadorJuego recibe el evento, lo identifica y actualiza su respectivo componenete.


### Strategy
El problema que resuelve Strategy es que al colocar minas y construir el tablero pudimos separar la lógica de construcción de la forma en la que se distribuyen las minas. De esta manera si en algún futuro nos interesara tener otra forma de distribuir las minas podemos hacerlo sin tocar la clase que construye el tablero.
La elección nuevamente fue por sugerencia del proyecto.


Strategy se establece en el codigo iniciando por `ColocaciónMinas`, la cual pide que cualquier clase que quiera implementar una forma de colocar minas deberá tener un método `colocar_minas()`,


```python
    def colocar_minas(self, tablero: Tablero, cantidad_minas: int) -> None:
        """Coloca `cantidad_minas` minas en el tablero."""
        pass
```

Ahora bien, la clase que tiene la forma en que se realiza la colocación es `ColocaciónAleatoria`, la cual hereda de `ColocacionMinas`, que elige donde irán las minas evitando repetir posiciones.

El método en cuestión obtiene las casillas disponibles en base a sus coordenadas y las agrega en una lista y se manera aleatoria selecciona las coordenadas donde estarán las minas, para finalmente colocarlas en sus respectivas casillas.


Ahora al ver la clase de `ConstructorTablero` podemos observar:

```python
    def __init__(self, estrategia: ColocacionMinas) -> None:
    self._estrategia = estrategia
```

Lo que nos indica que al crear un objeto de `ConstructorTablero` debemos propircuonar uan estrategia de tipo ColocaciónMinas. Entonces el constructor no tiene neccesidad de saber la forma en que se colocan las minas, solo debe saber que debe estar implementado el método `colocar_minas()`. Una vez creado el tablero tneemos:

```python
    self._estrategia.colocar_minas(tablero, configuracion.minas, excluidas)
```

Esto colocara las minas cuando se construye el tablero.