## 1. Definición del problema

El proyecto consiste en desarrollar una versión del juego Buscaminas utilizando Python y una interfaz gráfica. El programa recibe como entradas la dificultad seleccionada por el usuario y las acciones que realiza sobre el tablero, como descubrir casillas y colocar o retirar banderas.

A partir de la dificultad seleccionada se construye un tablero con las dimensiones y la cantidad de minas correspondientes. La distribución inicial de minas se vuelve a generar al realizar el primer descubrimiento, protegiendo la casilla seleccionada y sus vecinas para que el primer clic sea seguro. Durante la partida, el programa procesa las acciones del usuario y comprueba las condiciones de victoria o derrota.

Como resultado, muestra el estado actualizado del tablero, la cantidad de minas restantes y el tiempo transcurrido. Al finalizar, presenta un mensaje que indica si el usuario ganó o perdió y muestra el tiempo final, con una opción para cerrar el aviso.


## 2. Arsenal

Se eligió Python porque permite implementar la lógica del juego mediante programación orientada a objetos y facilita la separación de responsabilidades y la organización del código en módulos. También se consideró su legibilidad, la cantidad de bibliotecas disponibles y su utilidad como herramienta de aprendizaje, ya que no todos los integrantes del equipo tenían la misma experiencia con este lenguaje que con Java.

Para la interfaz gráfica se utilizó Tkinter, una biblioteca incluida en la instalación estándar de Python que permite construir ventanas, botones, etiquetas y otros elementos visuales, además de gestionar los eventos generados por las interacciones del usuario. Se eligió principalmente porque estaba disponible sin instalar dependencias adicionales.


## 3. Análisis del Problema
### Supuestos
1. Se tendrán 3 niveles de dificultad que determinan tamaño del tablero y cantidad de minas.
Fácil (9 filas x 9 columnas) con 10 minas
Medio (16 filas x 16 columnas) con 40 minas
Difícil (16 filas x 30 columnas) con 99 minas

2. Las minas se colocan aleatoriamente. Al realizar el primer descubrimiento, se genera nuevamente la distribución para excluir la casilla seleccionada y sus vecinas. Si no hay suficientes posiciones disponibles para proteger toda esa zona, se protege únicamente la casilla seleccionada.

3. El usuario selecciona un nivel de dificultad para cada partida. De manera predeterminada, el clic izquierdo descubre una casilla y el clic derecho coloca o retira una bandera; la interfaz también permite seleccionar un modo de interacción para usar el clic izquierdo con banderas. Si descubre una mina, pierde; si descubre todas las casillas sin mina, gana. Después puede iniciar una nueva partida.

4. El usuario podrá ver cuántas minas restan y el tiempo transcurrido. El temporizador comienza con la primera acción válida que inicia la partida, ya sea descubrir una casilla o colocar o retirar una bandera.

### Casos límite
1. Las casillas de los bordes y las esquinas deben considerar únicamente las vecinas que se encuentran dentro de los límites del tablero.

2. Al seleccionar una casilla sin mina, esta debe mostrarse. Si no tiene minas vecinas, también deben descubrirse las casillas vacías adyacentes; la expansión se detiene al llegar a casillas que tienen minas vecinas.

3. Las acciones permitidas sobre una casilla son descubrirla o colocar y retirar una bandera, siempre que su estado lo permita.

4. Una vez terminada la partida, ya sea por victoria o derrota, el tablero queda deshabilitado y no acepta más jugadas. El usuario puede cerrar la ventana del resultado y utilizar las opciones de la interfaz, como reiniciar o seleccionar otra dificultad.


### Requisitos funcionales
1. Seleccionar una dificultad debe cambiar el tamaño del tablero y la cantidad de minas.

2. La interfaz debe mostrar el tiempo, el estado de la partida y las minas restantes, además de ofrecer un selector de dificultad y un botón para reiniciar

3. El clic izquierdo debe descubrir casillas cuando está seleccionado el modo de descubrimiento

4. El clic derecho debe colocar o quitar banderas; también se puede seleccionar el modo de banderas para realizar esta acción con el clic izquierdo

5. Al descubrir una casilla, siempre y cuando no sea mina, mostrará el número de minas vecinas.

6. Si descubres una casilla vacía, y hay más casillas vacías como vecinas, automáticamente deben descubrirse.

7. Casillas descubiertas no se vuelven a descubrir.

8. El temporizador comienza con la primera acción válida que inicia la partida: descubrir una casilla o colocar o retirar una bandera.

9. Descubrir una mina termina la partida.

10. Si todas las casillas sin mina son descubiertas termina la partida.

11. Terminada la partida el tablero no acepta clics

12. Ya sea por victoria o derrota, aparece una ventana secundaria que indica el resultado y el tiempo transcurrido en formato minutos:segundos. Incluye un botón «Aceptar» que cierra esa ventana. Mientras el aviso está abierto, la ventana principal queda bloqueada; después de cerrarlo, el tablero continúa deshabilitado, pero el usuario puede reiniciar la partida o seleccionar otra dificultad.

### Requisitos no funcionales.
1. La interfaz debe ser sencilla.
2. El código está organizado en tres partes: controlador, modelo y vista.
3. La lógica del juego está separada de la interfaz gráfica.
4. El programa respeta las reglas del Buscaminas.


## 4. Patrones de diseño
### Observer
Uno de los requisitos que tiene nuestro proyecto es que el motor (modelo) no debe depender de la interfaz , es decir, que no podiamos hacer que la clase Juego actualizará por si misma los componentes visuales como PanelTablero, PanelEstado y FinPartida. Para resolver el querer comunicar los cambios que ocurren durante una partida con la interfaz gráfica se implemento el patrón Observer.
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

El método `notificar_observadores()` recibirá un evento y llamará al método actualizar de cada observador.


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

En otras palabras PresentadorJuego recibe el evento, lo identifica y actualiza su respectivo componente.


### Strategy
El problema que resuelve Strategy es que al colocar minas y construir el tablero pudimos separar la lógica de construcción de la forma en la que se distribuyen las minas. De esta manera si en algún futuro nos interesara tener otra forma de distribuir las minas podemos hacerlo sin tocar la clase que construye el tablero.
La elección nuevamente fue por sugerencia del proyecto.


Strategy se establece en el codigo iniciando por `ColocaciónMinas`, la cual pide que cualquier clase que quiera implementar una forma de colocar minas deberá tener un método `colocar_minas()`,


```python
    def colocar_minas(self, tablero: Tablero, cantidad_minas: int, excluidas=frozenset()) -> None:
        """Coloca `cantidad_minas` minas evitando las coordenadas excluidas."""
        pass
```

Ahora bien, la clase que tiene la forma en que se realiza la colocación es `ColocaciónAleatoria`, la cual hereda de `ColocacionMinas`, que elige donde irán las minas evitando repetir posiciones.

El método en cuestión obtiene las casillas disponibles en base a sus coordenadas y las agrega en una lista y se manera aleatoria selecciona las coordenadas donde estarán las minas, para finalmente colocarlas en sus respectivas casillas.


Ahora al ver la clase de `ConstructorTablero` podemos observar:

```python
    def __init__(self, estrategia: ColocacionMinas) -> None:
    self._estrategia = estrategia
```

Lo que nos indica que al crear un objeto de `ConstructorTablero` debemos proporcionar una estrategia de tipo ColocaciónMinas. Entonces el constructor no tiene necesidad de saber la forma en que se colocan las minas, solo debe saber que debe estar implementado el método `colocar_minas()`. Una vez creado el tablero tenemos:

```python
    self._estrategia.colocar_minas(tablero, configuracion.minas, excluidas)
```

Esto coloca las minas al construir el tablero. El parámetro `excluidas` permite reservar determinadas coordenadas; `Juego` lo utiliza al generar la distribución definitiva durante el primer descubrimiento para proteger la primera casilla y sus vecinas. Si no caben todas las minas fuera de esa zona, `Juego` vuelve a construir el tablero protegiendo únicamente la casilla seleccionada.

En este proyecto, `ConstructorTablero` centraliza los pasos de creación y preparación del tablero, por lo que se utiliza la idea de Builder. No implementa una interfaz fluida ni todas las variantes del patrón Builder clásico.
