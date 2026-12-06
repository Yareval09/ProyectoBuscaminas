# Reporte de uso de modelos de lenguaje

**Proyecto:** Buscaminas con interfaz gráfica (Programación Orientada a Objetos)

## Parte 1: Diseño y arquitectura

### Prompt 1: Análisis de diseño antes de programar

**Herramienta:**

Claude

**Prompt usado:**

> Estoy desarrollando un proyecto de Programación Orientada a Objetos que consiste en implementar el Buscaminas con interfaz gráfica. Antes de generar cualquier código, necesito únicamente un análisis de diseño y arquitectura.
>
> Quiero que compares Java y Python, que propongas las clases necesarias (sin código, sin atributos ni métodos), que plantees una arquitectura MVC, que analices qué patrones de diseño serían adecuados (sin agregarlos artificialmente) y que entregues un diagrama conceptual textual de clases, una lista de clases imprescindibles y otra de opcionales. Debe cubrir tableros fácil, medio y difícil, minas aleatorias, estados de casilla (cubierta, descubierta y con bandera), expansión automática de casillas vacías, victoria y derrota, temporizador, reinicio e interfaz basada en eventos del ratón.
>
> Prioriza un diseño limpio, extensible y mantenible, de modo que se puedan añadir nuevos niveles de dificultad, nuevas estrategias para colocar minas y otras interfaces gráficas sin modificar el motor del juego.

**¿Por qué se usó la herramienta?**

El enunciado del proyecto dice que el enfoque principal es el diseño: el motor debe estar separado de la interfaz y se deben aplicar patrones justificados. Queríamos contrastar una propuesta de arquitectura y de patrones antes de escribir código, para no descubrir problemas de separación entre motor e interfaz cuando ya estuviera todo hecho.

**Qué se aceptó tal cual:**

- La separación Modelo / Vista / Controlador y la regla de que `modelo/` no importe nada de la interfaz.

- Las ideas de diseño propuestas y su justificación: Strategy para intercambiar la forma de colocar minas, Observer para avisar a la vista, una representación de estados mediante `Enum` y transiciones para las casillas y la partida, `ConstructorTablero` para centralizar la creación del tablero y `Juego` como punto de acceso principal a las operaciones del motor. En el código, State, Builder y Facade se utilizan como referencias de diseño, no como implementaciones completas de todas las variantes clásicas de esos patrones.

**Qué se corrigió o descartó, y por qué:**

- La recomendación de usar Java se descartó después de plantear el criterio de practicidad y rapidez (ver Prompt 2).

### Prompt 2: Elección de lenguaje y biblioteca gráfica

**Herramienta:**

Claude

**Prompt usado:**

> Entonces, ¿qué recomiendas más, Java o Python? No es obligatorio hacerlo con ninguno de los dos; por simple practicidad y rapidez, ¿qué recomiendas?


**¿Por qué se usó la herramienta?**

El primer análisis se inclinaba por Java por su rigor de diseño, pero el lenguaje no era obligatorio y buscábamos rapidez. Pedimos una recomendación con ese nuevo criterio.

**Qué se aceptó tal cual:**

Usar Python con Tkinter, que viene incluido con Python y cubre eventos de ratón y temporizador sin dependencias adicionales.

**Qué se corrigió o descartó, y por qué:**

- Se descartó Java, que era la recomendación de la primera respuesta, porque el criterio pasó a ser la rapidez y no el rigor de los tipos.

### Prompt 3: El primer clic podía ser una mina

**Herramienta:**

Claude

**Prompt usado:**

> Mientras lo probaba, encontré algunos problemas: a veces, al descubrir la primera casilla, no se descubren casillas alrededor, y también puede pasar que el primer clic caiga en una mina; no sé si eso debería poder ocurrir.

Después se pegó el código de `Juego.py`:

> Este es el código de `Juego`, ¿qué hay que cambiar?

**¿Por qué se usó la herramienta?**

Era un error de diseño que no encontrábamos a simple vista: las minas se colocaban al empezar la partida, antes de que el jugador hiciera clic.

**Qué se aceptó tal cual:**

- El diagnóstico: el primer clic debe ser siempre seguro, y para que además se abra una zona hay que proteger la casilla pulsada y sus vecinas.

- La solución en `Juego`: colocar las minas en el primer clic, conservar las banderas puestas antes y, si no caben las minas fuera de la zona protegida, proteger solo la casilla pulsada.

**Qué se corrigió o descartó, y por qué:**

- No se cambió la regla del temporizador: poner una bandera sigue iniciando la partida, como estaba en nuestro código original.

### Prompt 4: Orden para diseñar las clases

**Herramienta:**

ChatGPT

**Prompt usado:**

> Busco crear un juego de Buscaminas. Me tocaron las siguientes clases, con estas tareas:
>
> - `PresentadorJuego`: implementa `ObservadorJuego`, recibe los eventos del motor y actualiza `PanelTablero`, `PanelEstado` y `FinPartida`.
>
> - `FinPartida`: anuncia la victoria o la derrota y ofrece reiniciar el juego.
>
> - `SelectorDificultad`: lista los `NivelesDificultad` y avisa al controlador cuando se elige uno.
>
> - `PanelEstado`: muestra el tiempo transcurrido, las minas restantes y el botón de reinicio.
>
> - `PanelTablero`: dibuja la cuadrícula y captura los clics del ratón.
>
> - `VentanaPrincipal`: ventana que contiene el panel de estado arriba, el tablero en el centro y el selector de dificultad.
>
> - `Main`: crea las piezas y las conecta entre sí.
>
> Para evitar complicar demasiado todo, ¿en qué orden me recomiendas diseñar las clases?

**¿Por qué se usó la herramienta?**

Queríamos evitar depender de clases que aún no hubieran sido diseñadas, y no sabíamos por cuál empezar.

**Qué se aceptó tal cual:**

El orden sugerido para diseñar las clases.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 5: Cómo se enlazan las clases

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo se enlazan estas clases? Me refiero a qué métodos llamamos de cada clase, y así.

**¿Por qué se usó la herramienta?**

Queríamos una noción general de cómo interactuarían las clases y de cómo se unirían entre sí.

**Qué se aceptó tal cual:**

Toda la explicación.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 6: Elementos de Tkinter necesarios para el proyecto

**Herramienta:**

ChatGPT

**Prompt usado:**

> Muéstrame los elementos necesarios de Tkinter para este proyecto.

**¿Por qué se usó la herramienta?**

Era una explicación para recordar cómo funciona Tkinter.

**Qué se aceptó tal cual:**

La respuesta completa.

**Qué se corrigió o descartó, y por qué:**

Nada. Como la respuesta estaba enfocada en el Buscaminas, todo resultó útil.

### Prompt 7: Cómo crear cada casilla del tablero

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo podría crear cada cuadro del Buscaminas?

**¿Por qué se usó la herramienta?**

No sabíamos cómo representar cada casilla del tablero en la ventana.

**Qué se aceptó tal cual:**

- El consejo de manejar cada casilla como un botón, con el método `_crear_botones`.

- Una función auxiliar, `_click_derecho`, para detectar el clic derecho, que complementó la parte donde habíamos definido cómo detectarlo.

**Qué se corrigió o descartó, y por qué:**

Nada en ese momento.

### Prompt 8: Cómo crear una etiqueta para mostrar el tiempo

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo creo un botón en Tkinter? En este caso, por ejemplo, quiero que me enseñe el tiempo.

**¿Por qué se usó la herramienta?**

Necesitaba un ejemplo de cómo crear una etiqueta para mostrar el tiempo transcurrido.

**Qué se aceptó tal cual:**

El ejemplo completo, que usé como base para las demás etiquetas del panel.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 9: Cómo distribuir las etiquetas en el panel

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo distribuyo las etiquetas en el panel? Serían las etiquetas de tiempo, minas y estado, además del botón de reiniciar.

**¿Por qué se usó la herramienta?**

Solo necesitaba saber cómo colocarlas en el panel y qué poner en los parámetros del método `.pack()`.

**Qué se aceptó tal cual:**

La respuesta completa.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 10: Explicación de un fragmento del código de un compañero

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Puedes explicarme esta parte del código de mi compañero?

Se pegó el `__init__` de `NivelesDificultad`, que guarda en un diccionario la configuración de cada nivel: fácil (9x9 con 10 minas), medio (16x16 con 40 minas) y difícil (16x30 con 99 minas).

**¿Por qué se usó la herramienta?**

Esa parte del código generó algo de confusión y necesitaba entender cómo funcionaba para usarla desde la interfaz.

**Qué se aceptó tal cual:**

Toda la explicación.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 11: Menú de selección de dificultad

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo creo un menú de selección de dificultad con Tkinter?

**¿Por qué se usó la herramienta?**

Para obtener lo necesario para crear el menú de selección.

**Qué se aceptó tal cual:**

La respuesta, que dio lo necesario para crear el menú.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 12: Guardar la dificultad seleccionada

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo puedo guardar la opción de dificultad que es seleccionada y que, de la misma manera, establezca la dificultad base en fácil? Estoy pensando en conectarla a un botón de selección de dificultad.

**¿Por qué se usó la herramienta?**

Esa necesidad apareció como una sugerencia en la respuesta de la consulta anterior, pero no supimos implementarla, así que pedimos más información.

**Qué se aceptó tal cual:**

La sugerencia de usar `StringVar` para guardar la opción elegida y fijar el nivel fácil como valor inicial.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 13: Cómo funciona StringVar

**Herramienta:**

ChatGPT

**Prompt usado:**

> No entiendo bien cómo funciona `StringVar`; explícamelo de nuevo, por favor.

**¿Por qué se usó la herramienta?**

No habíamos comprendido bien el funcionamiento de esta variable, así que volvimos a preguntar.

### Prompt 14: Ventana de victoria o derrota

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo creo la ventana que indica que ganaste o perdiste en el juego?

**¿Por qué se usó la herramienta?**

Necesitábamos una ventana aparte que anunciara el resultado de la partida.

**Qué se aceptó tal cual:**

La recomendación de usar `Toplevel`, que genera una ventana secundaria. La consideramos una respuesta válida.

**Qué se corrigió o descartó, y por qué:**

Se rechazó la sugerencia de permitir que el usuario modifique el tamaño de la ventana, porque no le vimos sentido a que se pueda cambiar el tamaño de la ventana de victoria.

### Prompt 15: Colocación aleatoria de las minas

**Herramienta:**

ChatGPT

**Prompt usado:**

> ¿Cómo hago que las minas se coloquen aleatoriamente?

**¿Por qué se usó la herramienta?**

Necesitábamos saber cómo conectar la colocación aleatoria de las minas con la construcción del tablero.

**Qué se aceptó tal cual:**

Lo sugerido por la IA: crear un objeto de la clase `ColocacionAleatoria` y pasárselo al constructor del tablero.

**Qué se corrigió o descartó, y por qué:**

Nada.

### Prompt 16: Plan de trabajo

**Herramienta:**

Gemini

**Prompt usado:**

> Te paso el resumen del proyecto. ¿Qué debo hacer primero y cuánto tiempo tardaría? Además, ¿la colocación de minas debe asegurar que el tablero se pueda ganar?

**¿Por qué se usó la herramienta?**

Para decidir por dónde empezar, calcular cuánto tiempo reservar para nuestras clases y aclarar una duda de diseño sobre la colocación de las minas.

**Qué se aceptó tal cual:**

- El orden de trabajo que propuso.

- La aclaración de que, según las reglas del juego, las minas se colocan al azar sin garantizar que el tablero sea resoluble.

**Qué se corrigió o descartó, y por qué:**

Se corrigieron los nombres de métodos que traía el resumen del proyecto, después de leer el código real de `Tablero.py` y `Casilla.py` (ver "Casos en que el modelo de lenguaje se equivocó").

### Prompt 17: `ConfiguracionDificultad`

**Herramienta:**

Gemini

**Prompt usado:**

> Explícame qué debe hacer la clase `ConfiguracionDificultad`, no cómo hacerla.


**¿Por qué se usó la herramienta?**

Queríamos entender qué responsabilidad tenía la clase para escribirla por nuestra cuenta, sin recibir el código hecho.

**Qué se aceptó tal cual:**

- Usar `@dataclass(frozen=True)` para que la configuración sea inmutable.

- Validar los datos con `__post_init__`.

**Qué se corrigió o descartó, y por qué:**

- El primer intento copiaba los métodos de `Coordenada` y usaba campos distintos a los que espera `Juego`. Se reescribió con los campos `filas`, `columnas`, `minas` y `nombre`, con sus reglas de validación.

- Se quitó `order=True`, porque no tenía sentido ordenar configuraciones.

### Prompt 18: `NivelesDificultad`

**Herramienta:**

Gemini

**Prompt usado:**

> Te paso mi versión de `NivelesDificultad`. ¿Está terminada?

**¿Por qué se usó la herramienta?**

Para saber si la clase estaba completa y detectar qué le faltaba o fallaba.

**Qué se aceptó tal cual:**

- Usar un diccionario como catálogo de niveles.

- Las versiones corregidas de los métodos `listar` y `registrar`.

**Qué se corrigió o descartó, y por qué:**

- La primera versión no guardaba nada: usaba `if/elif` en lugar de un diccionario.

- Se corrigieron varios errores de sintaxis y de lógica: llaves en vez de paréntesis, comillas en la clave del diccionario, una clave repetida que sobrescribía "Facil", `self.niveles` en vez de `self._niveles` y `=` en vez de `in`.

**Decisión propia:**

`registrar` rechaza los nombres repetidos en lugar de sobrescribirlos.

### Prompt 19: `ColocacionMinas` y `ColocacionAleatoria` (patrón Strategy)

**Herramienta:**

Gemini

**Prompt usado:**

> Te paso mis intentos de `ColocacionMinas` y `ColocacionAleatoria`. ¿Qué está fallando?

**¿Por qué se usó la herramienta?**

Las dos clases no funcionaban y no encontrábamos el error.

**Qué se aceptó tal cual:**

El método final de `ColocacionAleatoria`, con `random.sample` sobre `list(tablero.coordenadas())`.

**Qué se corrigió o descartó, y por qué:**

- En `ColocacionMinas`: había un `import` copiado de `Observador`, los parámetros estaban escritos al revés (`int: CantidadMinas`), el método estaba en camelCase y faltaba un parámetro.

- En `ColocacionAleatoria`: `random.sample` no tenía el segundo argumento, no se colocaba ninguna mina, sobraba un `import` de `NivelesDificultad` y el ciclo estaba fuera del método.

**Decisión del equipo:**

La clase se llama `ColocacionMinas`, no `EstrategiaColocacionMinas`.

**Verificación:**

Con 10 minas en un tablero de 9×9, `total_minas` fue 10.

### Prompt 20: `ConstructorTablero`

**Herramienta:**

Gemini

**Prompt usado:**

> Te paso mi intento de `ConstructorTablero`; estoy perdido.

**¿Por qué se usó la herramienta?**

No sabíamos cómo armar el tablero ni cómo calcular las minas vecinas de cada casilla.

**Qué se aceptó tal cual:**

Las cinco líneas del ciclo que cuenta las minas vecinas.

**Qué se corrigió o descartó, y por qué:**

- Se pasaba `columnas` dos veces en vez de `filas`.

- Se usaba `tablero._estrategia` en lugar de `self._estrategia`.

- Se pasaba `NivelesDificultad` en lugar de `configuracion.minas`.

- La clase heredaba de `ColocacionMinas` sin deber hacerlo.

- Se había pegado por error el código de `NivelesDificultad` en ese archivo.

**Verificación:**

El nivel Difícil dio un tablero de 16×30 con 99 minas.

### Prompt 21: `EvaluadorVictoria`

**Herramienta:**

Gemini

**Prompt usado:**

> Te paso mi versión de `EvaluadorVictoria`, hecha con un ciclo. ¿Bastaría con restar las minas de las casillas descubiertas?


**¿Por qué se usó la herramienta?**

Para saber si una comparación sencilla era suficiente para detectar la victoria, en lugar de recorrer el tablero.

**Qué se aceptó tal cual:**

Comparar `total_descubiertas` con `total_casillas - total_minas`. La línea final se escribió con ayuda de Copilot, y se entendió por qué `==` compara y no asigna.

**Qué se corrigió o descartó, y por qué:**

- Se descartó el primer intento (un ciclo con `return True`), porque daba una victoria falsa.

- Se descartó agregar un método `hay_derrota`, porque `Juego` termina la partida antes de llamar al evaluador.

### Prompt 22: `Temporizador`

**Herramienta:**

Copilot y Gemini

**Prompt usado:**

> Te paso el borrador que me sugirió Copilot, que solo cambia una bandera. ¿Qué le falta para que cuente segundos?

**¿Por qué se usó la herramienta?**

El borrador autocompletado no contaba el tiempo y necesitábamos saber qué faltaba para que lo hiciera.

**Qué se aceptó tal cual:**

El hilo con `daemon=True`, que usa `threading.Event` y `wait(1)` para contar cada segundo.

**Qué se corrigió o descartó, y por qué:**

- El primer intento usaba `target=self._segundos`, que es un número y no una función, tenía dos métodos `iniciar` y el método `reiniciar` usaba `clear()` en lugar de `set()`. Se corrigió con un método `_contar` y una revisión de `is_alive()` para no crear dos hilos.

- Se descartó la versión de Gemini, que usaba un callback `al_actualizar`, porque queríamos escribirla nosotros y la conexión con `Juego` no estaba acordada con el equipo.

**Verificación:**

Una prueba a mano imprimió 3, 3 y 0: cuenta los segundos, conserva el valor al detener y vuelve a 0 al reiniciar.

### Prompt 23: Comentarios, docstrings y pruebas unitarias

**Herramienta:**

Gemini

**Prompt usado:**

> Dame mi código con comentarios y escríbeme las pruebas unitarias de mis clases.


**¿Por qué se usó la herramienta?**

Para documentar el código y tener pruebas unitarias del motor, que forman parte de la evaluación.

**Qué se aceptó tal cual:**

- Los comentarios y docstrings.

- Los archivos de `tests/`, incluida `ColocacionFija`, una estrategia que pone las minas en coordenadas fijas para poder hacer pruebas deterministas.

**Qué se corrigió o descartó, y por qué:**

Las pruebas se ejecutaron con `python3 -m unittest discover -s tests -t . -v`. El resultado concreto debe registrarse a partir de la ejecución que realizó el equipo; este reporte no debe dejar un marcador de «completar» ni afirmar un número de pruebas aprobadas sin conservar esa evidencia.

### Prompt 24: Organización y desarrollo de las clases

**Herramienta:**

ChatGPT

Al principio se uso Gemini pero como ChatGPT daba explicaciones mas 
detalladas y mas completas se descarto el uso de Gemini 

**Prompt usado:**

> Me tocaron las siguientes clases para mi proyecto de Modelado y Programacion;`EstadoJuego`, `EventoJuego`, `Observador`, `Juego`
`ControladorJuego`

Se explico de que era el proyecto, lo que se necesitaba hacer, las indicaciones del profesor y la organizacion que ya teniamos

> Como me recomiendas empezar?, necesito las clases de alguno de mis compañeros antes de empezar a hacer las mias?

**¿Por qué se usó la herramienta?**

Queria saber en que orden me convenia hacer mis clases, ya que algunas dependian de las clases de mis compañeros y no sabia hasta que punto podia avanzar sin tener el codigo de ellos

**Qué se aceptó tal cual:**

El orden que sugirio para hacer las clases, empezando por `EstadoJuego`, `EventoJuego` y `Observador`, dejando `Juego` y `ControladorJuego` para despues

**Qué se corrigió o descartó, y por qué:**

Como empece antes que mis compañeros, tuve que corregir `Juego` en varias ocaciones conforme mis compa;eros agregaban sus partes del trabajo


### Prompt 25: Validaciones de EstadoJuego

**Herramienta:**

ChatGPT

**Prompt usado:**

> Crees que sea mejor tener un metodo en EstadoJuego para saber si puedo descubrir una casilla y otro para saber si puedo colocar una bandera, o seria mejor tener un solo metodo que me diga si la partida ya termino y hacer las demas validaciones en Juego?

**¿Por qué se usó la herramienta?**

Al hacer `EstadoJuego` me di cuenta de que algunas de las condiciones que necesitaba comprobar eran practicamente las mismas, queria saber si realmente necesitaba tener varios metodos para hacer esas comprobaciones

**Qué se aceptó tal cual:**

Usamos un enumerado para representar los cuatro estados del juego y un metodo llamado `esta_terminada()` para saber si la partida ya termino

**Qué se corrigió o descartó, y por qué:**

Quitamos los metodos `permite_descubrir()` y `permite_bandera()` que se consideraron al inicio ya que ambos comprobaban practicamente lo mismo y podiamos hacer esas comprobaciones desde `Juego`


### Prompt 26: Implementacion del patron Observer

**Herramienta:**

ChatGPT

**Prompt usado:**

> Teniendo en cuenta como tenemos organizadas las clases, como crees que seria mejor implementar Observer, como me recomiendas manejar los eventos y las notificaciones desde Juego para que mis compañeros puedan utilizarlos en sus clases?

**¿Por qué se usó la herramienta?**

Queria ver como implementar mejor Observer, principalmente como organizar los eventos y las notificaciones para que mi compañero pudiera utilizarlos al hacer la interfaz

**Qué se aceptó tal cual:**

Usamos un enumerado llamado `EventoJuego` para guardar los eventos y una clase abstracta `Observador` con el metodo `actualizar()`, tambien agregamos una lista en `Juego` para guardar los observadores y los metodos para agregarlos, eliminarlos y notificarlos

**Qué se corrigió o descartó, y por qué:**

Decidimos pasarle solamente el evento al observador en lugar de pasarle toda la informacion de la partida, ya que puede consultar en `Juego` la informacion que necesite


### Prompt 27: Responsabilidades de ControladorJuego

**Herramienta:**

ChatGPT

**Prompt usado:**

> Para el controlador crees que sea mejor que reciba directamente una Coordenada o que reciba la fila y la columna y construya la coordenada, tambien deberia comprobar si la jugada es valida antes de llamar a Juego o es mejor dejar esas comprobaciones en Juego?

**¿Por qué se usó la herramienta?**

Queria saber que tanto debia hacer el controlador, ya que algunas de las cosas que podia hacer el controlador eran cosas que tambien podia hacer dentro de `Juego` y no queria repetir codigo

**Qué se aceptó tal cual:**

Hicimos que el controlador recibiera la fila y la columna de la casilla, creara una `Coordenada` y se la pasara a `Juego`, tambien agregamos un metodo para crear una nueva partida con la dificultad que recibe de la interfaz

**Qué se corrigió o descartó, y por qué:**

Dejamos las validaciones dentro de `Juego`, ya que no tenia mucho sentido hacer las mismas comprobaciones en el controlador y despues volver a hacerlas en `Juego`


### Prompt 28: Revision de las clases durante su desarrollo

**Herramienta:**

ChatGPT

**Prompt usado:**

> Revisa esta clase y dime si puedo mejorar algo o si hay algun error

Este prompt se uso muchas veces para revisar las clases, normalmente le pasaba el codigo que tenia para que lo revisara antes de continuar

**¿Por qué se usó la herramienta?**

Queria asegurarme de que las clases que iba haciendo estuvieran bien antes de empezar con las siguientes, tambien queria saber si habia alguna forma mas sencilla de hacer algunas cosas que ya habia programado

**Qué se aceptó tal cual:**

La mayoria de veces eran correcciones de sintaxis, en otras ocasiones tambien se aceptaron algunas recomendaciones para mejorar el codigo

Por ejemplo, comprobar que un observador no estuviera registrado antes de agregarlo a la lista, comprobar que existiera antes de eliminarlo y separar las validaciones de las jugadas en un metodo para no tener que repetirlas en otros metodos de `Juego`

**Qué se corrigió o descartó, y por qué:**

Algunas veces Chat proponia agregar mas metodos de los que necesitabamos o cambiar partes del codigo que ya funcionaban, en esos casos preferi mantener lo que ya tenia


### Prompt 29: Desarrollo de la clase Juego

**Herramienta:**

ChatGPT

**Prompt usado:**

> Como consideras que deberia ir construyendo la clase Juego?, que metodos me recomiendas hacer primero y cuales seria mejor dejar para cuando tenga las clases de mis compañeros?

**¿Por qué se usó la herramienta?**

`Juego` era la clase mas grande de las que me tocaron y era la que mas dependia de las clases de mis compañeros, queria ir haciendo la clase por partes para entender bien que hacia cada metodo antes de pasar al siguiente

**Qué se aceptó tal cual:**

El orden que sugirio para hacer los metodos, empezando por el constructor, los atributos y los metodos para consultar el estado, el tablero y el tiempo, despues los metodos de los observadores, la creacion de partidas y finalmentepor ultimo los metodos para descubrir casillas, colocar banderas y terminar la partida

**Qué se corrigió o descartó, y por qué:**

Fui cambiando algunos metodos conforme mis compañeros iban terminando sus clases

### Prompt 30: Dependencias entre las clases del equipo

**Herramienta:**

ChatGPT

**Prompt usado:**

> De las clases de mis compañeros cuales dependen de mi y viceversa, que tengo que tener en cuenta al hacer mis metodos para que sean compatibles con los suyos?

**¿Por qué se usó la herramienta?**

Como cada quien estaba haciendo sus clases por separado necesitaba saber que metodos de mis compañeros iba a utilizar y que metodos de mis clases iban a utilizar ellos, para poder ponernos de acuerdo y evitar problemas al juntar todo el codigo

**Qué se aceptó tal cual:**

Realmente solo me explicaco como se relacionaban nuestras clases, cuales clases necesitaban `Juego` y los metodos que necesitaba tener el controlador para que la interfaz pudiera comunicarse con el juego

**Qué se corrigió o descartó, y por qué:**

Se cambiaron algunos nombres de metodos, parametros y la forma  de acceder a los atributos conforme los demas iban terminando sus clases


### Prompt 32: Revisión de los cambios del repositorio

**Herramienta:**

ChatGPT

**Prompt usado:**

> Revisa los cambios que hicieron mis compañeros en el repositorio y asegurate de que todo funcione bien con nuestras clases, dime si necesito cambiar algo de lo que ya hice

Este prompt tambien se utilizo varias veces, principalmente cada vez que se hacian cambios o agregaban nuevas clases al repositorio

**¿Por qué se usó la herramienta?**

Queria asegurarme de que los cambios que iban haciendo mis compañeros no causaran problemas con mis clases y que tampoco mis cambios causaran problemas con las suyas

**Qué se aceptó tal cual:**

Las correcciones relacionadas con los nombres de los metodos y los parametros que recibian, tambien sobre como se comunicaban las clases de la interfaz con el controlador y con `Juego`

**Qué se corrigió o descartó, y por qué:**

Corregi algunas llamadas a metodos y formas de acceder a los atributos que no coincidian con el codigo de los demas


### Prompt 33: Mejoras en la interfaz y el sistema de temas

**Herramienta:**

ChatGPT

**Prompt usado:**

> Hay alguna forma de hacer que la interfaz se vea mejor, ponerle color o establecer un sistema de themes, oscuro, claro o de otros colores, sin modificar demasiado lo que mis compañeros ya hicieron?

**¿Por qué se usó la herramienta?**

Aunque la interfaz ya funcionaba ver si se podia mejorar su apariencia sin afectar mucho a lo que mis compa;eros ya habian echo, pero conforme lo fui hablando con Chat, la idea fue evolucionando un poco, y al final decidi por agregar temas para cambiar la apariencia

**Qué se aceptó tal cual:**

Creamos un archivo llamado `Temas.py` para guardar los colores de los tres temas, oscuro, pastel y verde, las paletas de colores fueron elegidas por Chat, se agrego un selector para cambiar entre ellos sin reiniciar la partida, tambien cambio la distribucion de los componentes, los colores de las casillas y los numeros, agregamos los botones para descubrir y poner banderas y ajustamos el tamaño del tablero al tamaño de la ventana

**Qué se corrigió o descartó, y por qué:**

En un principio se propuso utilizar `Canvas` para dibujar las casillas, hicimos una primera version utilizando Canvas pero para hacerlo se tendria que cambiar bastante del codigo original de mi compa;ero, cosa que no queria hacer


----------------------------------------------------------------------------------------------------------------------------------------------------------

## Casos en que el modelo de lenguaje se equivocó

1. **Nombres de métodos que no existían.** El resumen del proyecto y la primera respuesta del modelo usaban `obtener_casilla` y `esta_descubierta()` como método. En el código real es `tablero.casilla(...)`, y `esta_descubierta` es una propiedad (sin paréntesis). Se detectó al leer `Tablero.py` y `Casilla.py`.

2. **Temporizador sin hilo (Copilot).** El esqueleto autocompletado solo cambiaba una bandera: `iniciar()` nunca creaba un hilo, así que el reloj no contaba. Se detectó al revisar el código y se confirmó con la prueba a mano.

3. **Nombre de clase presentado como obligatorio.** El modelo insistió en `EstrategiaColocacionMinas`, que viene del resumen del equipo. Se revisó el PDF del profesor, que no lo exige, y se dejó `ColocacionMinas`, que es el nombre acordado por el equipo.




--------------------------------------------------------------------------------------------------------------------

## Explicación del código

### `Coordenada`

**Archivo:**

`Coordenada.py`

**Explicación breve del código:**

Esta clase representa una posición del tablero mediante una fila y una columna. Está definida con `dataclass` en modo inmutable (`frozen=True`), por lo que una coordenada no se puede modificar una vez creada. También es ordenable (`order=True`): se compara primero por fila y luego por columna.

Al crearse, comprueba que la fila y la columna sean números enteros y que no sean negativos. No conoce el tamaño del tablero, así que no puede saber si una posición cae fuera de él; eso lo valida `Tablero`.

**Atributos:**

- `fila`: número de fila de la posición.

- `columna`: número de columna de la posición.

**Métodos:**

- `__post_init__()`: se ejecuta al crear la coordenada y valida que la fila y la columna sean enteros no negativos. Lanza `TypeError` si no son enteros y `ValueError` si son negativos.

- `desplazada(d_fila, d_columna)`: devuelve una nueva coordenada movida la cantidad de filas y columnas indicada. Lanza `ValueError` si el resultado queda negativo.

- `adyacentes()`: genera las coordenadas vecinas (hasta 8) alrededor de la posición, omitiendo las que quedarían con números negativos. El límite superior lo filtra `Tablero`.

**Relación con otras clases:**

No depende de otras clases del proyecto. Es utilizada directamente por `Tablero`, `CasillasVacias` y `Juego` para identificar posiciones, y por `PanelTablero` para convertir los clics en una posición del modelo. Las clases que recorren el tablero (como `ConstructorTablero` y `ColocacionAleatoria`) la usan de forma indirecta, a través de `Tablero.coordenadas()`.

### `EstadoCasilla`

**Archivo:**

`EstadoCasilla.py`

**Explicación breve del código:**

Esta clase define los estados en los que puede estar una casilla y qué cambios de estado están permitidos. Usa un `Enum` con tres valores: cubierta, descubierta y con bandera.

Las reglas están dentro del propio estado: una casilla cubierta puede descubrirse o recibir una bandera, una casilla con bandera solo puede quitarse la bandera y una casilla descubierta ya no cambia. Cada método devuelve el nuevo estado, porque los valores de un `Enum` no se pueden modificar, y lanza `ValueError` si el cambio no está permitido.

**Atributos:**

- `CUBIERTA`: la casilla todavía no se ha descubierto.

- `DESCUBIERTA`: la casilla ya fue descubierta.

- `CON_BANDERA`: la casilla tiene una bandera puesta.

**Métodos:**

- `puede_descubrirse()`: devuelve `True` solo si el estado es `CUBIERTA`.

- `puede_alternar_bandera()`: devuelve `True` si el estado no es `DESCUBIERTA`.

- `descubrir()`: devuelve el estado `DESCUBIERTA`. Lanza `ValueError` si la casilla tiene bandera o ya estaba descubierta.

- `alternar_bandera()`: pasa de `CUBIERTA` a `CON_BANDERA` y de `CON_BANDERA` a `CUBIERTA`. Lanza `ValueError` si la casilla ya está descubierta.

**Relación con otras clases:**

Depende de `Enum` de Python para crear los estados. Es utilizada por `Casilla`, que guarda uno de estos estados y le delega las reglas de cambio. También la consulta `Juego`.
### `Casilla`

**Archivo:**

`Casilla.py`

**Explicación breve del código:**

Esta clase representa una celda individual del tablero. Guarda si tiene una mina, cuántas minas hay en las casillas vecinas y su estado visible.

Su estado cambia cuando se descubre una casilla o cuando se coloca o retira una bandera. Las reglas que permiten esos cambios están definidas en `EstadoCasilla`; la presencia de una mina no determina por sí sola el cambio de estado.
**Atributos:**

- `MAX_MINAS_VECINAS`: constante del módulo con el máximo de minas vecinas posible (8).

- `_tiene_mina`: indica si la casilla tiene una mina.

- `_minas_vecinas`: guarda cuántas minas hay en las casillas vecinas.

- `_estado`: guarda el estado actual de la casilla (`EstadoCasilla`), que empieza en cubierta.

**Métodos:**

- `__init__(tiene_mina)`: crea la casilla, con o sin mina, sin minas vecinas y cubierta.

- `tiene_mina`, `minas_vecinas` y `estado`: propiedades que devuelven los datos de la casilla.

- `esta_cubierta`, `esta_descubierta` y `tiene_bandera`: propiedades que indican en qué estado está la casilla.

- `es_vacia`: propiedad que devuelve `True` si la casilla no tiene mina ni minas vecinas. Es la condición que activa la expansión en cascada.

- `colocar_mina()`: marca la casilla como una casilla con mina.

- `establecer_minas_vecinas(cantidad)`: guarda cuántas minas rodean a la casilla. Lanza `ValueError` si la cantidad no está entre 0 y 8.

- `puede_descubrirse()`: indica si la casilla se puede descubrir en su estado actual.

- `descubrir()`: descubre la casilla. Lanza `ValueError` si tiene bandera o ya estaba descubierta.

- `alternar_bandera()`: pone o quita la bandera. Lanza `ValueError` si la casilla ya está descubierta.

- `__repr__()`: devuelve un texto con los datos de la casilla (mina, vecinas y estado), útil para depurar.

**Relación con otras clases:**

Depende de `EstadoCasilla` para su estado y para las reglas de cambio. Es creada y almacenada por `Tablero`. La modifican `ConstructorTablero` y `ColocacionAleatoria` al preparar el tablero (colocar minas y calcular los números), `CasillasVacias` y `Juego` al descubrirla o poner banderas, y la consulta `PanelTablero` para dibujarla.

### `Tablero`

**Archivo:**

`Tablero.py`

**Explicación breve del código:**

Esta clase representa la cuadrícula completa de casillas. Al crearse, recibe el número de filas y de columnas, valida que sean enteros mayores o iguales a 1 y genera una casilla cubierta y sin mina para cada posición.

Es la única clase que conoce las dimensiones del tablero: sabe si una coordenada está dentro, entrega la casilla de cada posición y calcula cuáles son las vecinas de una casilla, ya filtradas para que no se salgan del tablero. Los totales de minas, banderas y casillas descubiertas se calculan en el momento recorriendo las casillas, así que siempre están actualizados.

**Atributos:**

- `_filas`: número de filas del tablero.

- `_columnas`: número de columnas del tablero.

- `_casillas`: lista de listas con todas las casillas, organizada por fila y columna.

**Métodos:**

- `__init__(filas, columnas)`: valida las dimensiones y crea todas las casillas. Lanza `TypeError` si no son enteros y `ValueError` si son menores que 1.

- `filas`, `columnas` y `total_casillas`: propiedades que devuelven las dimensiones del tablero y la cantidad total de casillas.

- `contiene(coordenada)`: indica si la coordenada está dentro del tablero.

- `casilla(coordenada)`: devuelve la casilla de esa posición. Lanza `IndexError` si está fuera del tablero.

- `coordenadas()`: recorre todas las coordenadas del tablero, fila por fila.

- `casillas()`: recorre todas las casillas del tablero, fila por fila.

- `vecinas(coordenada)`: devuelve las coordenadas vecinas que están dentro del tablero.

- `casillas_vecinas(coordenada)`: devuelve las casillas vecinas que están dentro del tablero.

- `total_minas`, `total_banderas` y `total_descubiertas`: propiedades que cuentan cuántas casillas tienen mina, bandera o están descubiertas.

- `__repr__()`: devuelve un texto con el tamaño del tablero.

**Relación con otras clases:**

Depende de `Casilla` para crear las celdas y de `Coordenada` para identificar posiciones. Es utilizada por `ConstructorTablero` para armar el tablero, por `ColocacionAleatoria` para colocar las minas, por `CasillasVacias` para la expansión, por `Juego` para consultar y modificar la partida y por `PanelTablero` para dibujarlo.

### `CasillasVacias`

**Archivo:**

`CasillasVacias.py`

**Explicación breve del código:**

Esta clase se encarga de la revelación en cascada. Cuando el jugador descubre una casilla, la clase la descubre y, si es una casilla vacía (sin mina ni minas vecinas), descubre automáticamente a sus vecinas. Si alguna de esas vecinas también es vacía, repite el proceso con ella; si tiene un número, se descubre pero ahí se detiene la propagación.

Para hacerlo usa una cola (`deque`) con las casillas vacías que faltan por revisar, en lugar de que el método se llame a sí mismo. 

**Atributos:**

- No tiene atributos propios.

**Métodos:**

- `expandir(tablero, origen)`: descubre la casilla `origen` y propaga la revelación si corresponde. Devuelve la lista de coordenadas descubiertas, con `origen` como primera. Si `origen` no se puede descubrir (tiene bandera o ya estaba descubierta), no cambia nada y devuelve una lista vacía. Lanza `IndexError` si `origen` está fuera del tablero. En `Juego`, este método se llama después de comprobar que la casilla inicial no contiene una mina.

**Relación con otras clases:**

Depende de `Tablero` para obtener las casillas y sus vecinas, de `Coordenada` para identificar posiciones y de `deque` para la cola de casillas pendientes. Usa también los métodos de `Casilla` (`puede_descubrirse`, `descubrir`, `es_vacia` y `tiene_mina`). Es utilizada por `Juego`, que la llama cada vez que el jugador descubre una casilla.

### `PanelTablero`

**Archivo:**

`PanelTablero.py`

**Explicación breve del código:**

Esta clase dibuja el tablero y detecta los clics del ratón. Su método `actualizar_tablero` inicia con `mostrar_minas=False` y `habilitado=True`, porque al principio no se muestran las minas y se puede hacer clic en cualquier casilla.

Para crear la cuadrícula se usa el método `_crear_botones`. Con dos ciclos `for`, crea un botón en cada posición del tablero y les asocia los eventos del ratón. El clic izquierdo se procesa mediante `_clic_izquierdo`, mientras que el clic derecho se procesa mediante `_clic_derecho`. Según el modo seleccionado, el clic izquierdo puede descubrir una casilla o colocar o retirar una bandera; el clic derecho también se comunica al controlador como una acción de bandera.

Para actualizar el tablero se obtienen la casilla, el botón y el texto de cada posición. La casilla se obtiene con el método auxiliar `_coordenada`, que convierte los índices en una coordenada, y el texto con `_obtener_texto`, que determina qué aparece en la casilla según si tiene mina, bandera o está cubierta.

**Atributos:**

- `controlador`: guarda el controlador al que se avisa de los clics.

- `botones`: guarda los botones que representan las casillas, organizados por fila y columna.

- `filas` y `columnas`: guardan el tamaño del tablero que se está mostrando.

- `tema`: guarda la configuración visual y los colores de la interfaz.

- `tablero`: guarda el tablero que se está mostrando.

- `mostrar minas`: indica si deben mostrarse las minas

-  `Habilitado` :Indica si el tablero permite recibir interacciones.

- `modo_bandera` : guarda el estado del modo de colocación de banderas.

- `contenedor` : Es el frame donde se colocan y organizan los botones.

**Métodos:**

- `__init__(master, controlador)`: crea el panel y guarda el controlador. Tambien inicializa el tema, crea el contenedor de los botones y asocia un evento para detectar cuando cambia el tamaño del panel.

- `actualizar_tablero(tablero, mostrar_minas, habilitado)`: actualiza el texto, color  y el estado de cada botón según las casillas del tablero. Guarda tambien la informacion del tablero para poder actualizarlo cuando se cambia de tema sin tener que crear una nueva partida.

- `_crear_botones(filas, columnas)`: crea un botón por cada posición del tablero y asocia los eventos de clic. Los botones se crean dentro del contenedor y se distribuyen de manera uniforme para poder ajustar su tamaño.

- `_obtener_texto(casilla, mostrar_minas)`: determina qué texto aparece en una casilla según si tiene mina, bandera o está cubierta.

- `_obtener_colores(casilla, mostrar_minas)`: determina los colores de fondo y texto de cada casilla.

- `_clic_derecho(evento, fila, columna)`: avisa al controlador de que se pulsó el botón derecho. Antes comprueba que el tablero siga habilitado.

- `_coordenada(fila, columna)`: convierte los índices en una `Coordenada` del modelo.

- `aplicar_tema(tema)`: aplica los colores y estilos del tema visual. Utiliza los botones que ya existen sin tener que crearlos nuevamente.

- `_ajustar_tamano(evento)`: ajusta el tamaño y la distribución del tablero cuando cambia el tamaño del panel. Calcula el tamaño de las casillas tomando en cuenta el espacio disponible y la cantidad de filas y columnas, centra el contenedor y ajusta el tamaño de letra de los botones.

- `_clic_izquierdo(fila, columna)`: comprueba si el tablero está habilitado. Si está seleccionado el modo bandera, avisa al controlador mediante `clic_derecho`; de lo contrario, utiliza `clic_izquierdo`.

- `establecer_modo(bandera)`: establece si está seleccionado el modo de colocar banderas.


**Relación con otras clases:**

Depende del controlador, al que avisa de los clics, y de `Tablero`, `Casilla` y `Coordenada` para leer lo que debe mostrar. Es utilizada por `PresentadorJuego`, que la actualiza cuando cambia el modelo, y se coloca dentro de `VentanaPrincipal`.

Utiliza tambien `Temas.py` para obtener los colores iniciales y recibe los cambios de tema y del modo de juego desde `VentanaPrincipal`.


### `PanelEstado`

**Archivo:**

`PanelEstado.py`

**Explicación breve del código:**

Esta clase se encarga de mostrar la información del estado actual de la partida (tiempo, minas restantes y estado) y de tener a la mano el botón de reinicio. Las etiquetas y el botón necesarios se crean con Tkinter y se colocan en su posición dentro del panel.

**Atributos:**

- `controlador`: guarda el controlador al que se avisa para empezar una nueva partida.

- `dificultad_actual`: guarda la dificultad con la que se reinicia la partida.

- `tiempo`, `minas` y `estado`: etiquetas que muestran el tiempo transcurrido, las minas restantes y el estado de la partida.

- `boton_reiniciar`: botón para empezar una nueva partida.

- `tema`: guarda la configuración visual y los colores de la interfaz.

- `estado_actual`: guarda el estado actual de la partida.

- `tarjetas`: guarda los tres contenedores donde se organizan los indicadores.

- `etiquetas`: guarda las etiquetas que identifican cada indicador.

- `barra_reinicio`: guarda el contenedor donde se coloca el botón de reinicio.


**Métodos:**

- `__init__(master, controlador, barra_reinicio=None)` : crea el panel, las etiquetas, las tarjetas y el botón de reinicio, además de organizar los elementos y aplicar el tema visual. Se agrego el parametro opcional `barra_reinicio` para poder colocar el boton en la parte superior de la ventana sin tener que cambiar la clase encargada de crearlo.

- `establecer_dificultad(dificultad)`: almacena la dificultad.

- `actualizar_estado(estado, tiempo, minas_restantes)`: actualiza las etiquetas de estado, tiempo y minas restantes. Utiliza `divmod()` para mostrar el tiempo en minutos y segundos, tambien modifica los mensajes del estado y llama a `_color_estado()` para actualizar su color.

- `_reiniciar()`: se comunica con el controlador para iniciar una nueva partida.

- `aplicar_tema(tema)`: aplica los colores y estilos del tema visual a los elementos del panel.

- `_color_estado()`: determina el color del indicador según el estado actual de la partida.

**Relación con otras clases:**

Depende del controlador, al que le pide una nueva partida. Es actualizada por `PresentadorJuego` y se coloca dentro de `VentanaPrincipal`.

Utiliza `Temas.py` para obtener los colores iniciales y recibe los cambios de tema desde `VentanaPrincipal`.

### `PresentadorJuego`

**Archivo:**

`PresentadorJuego.py`

**Explicación breve del código:**

Esta clase se encarga de recibir las notificaciones del modelo y, según el evento recibido, actualizar el tablero, la información de la partida y el cronómetro, o mostrar la pantalla de victoria o derrota.

Esto se hace con varios `if` y `elif` que, según el evento, actualizan el tablero o el estado. Hay casos particulares en los eventos `VICTORIA`, `DERROTA` y `PARTIDA_INICIADA`: en los dos primeros hay que tener en cuenta el estado de victoria o derrota, y en el último se programa la actualización del cronómetro para que se ejecute cada segundo.

Al crearse, la clase se registra a sí misma como observador del juego y crea la ventana de fin de partida (`FinPartida`). En el evento `DERROTA`, el tablero se actualiza mostrando todas las minas; tanto en `VICTORIA` como en `DERROTA` se muestra la ventana final con el tiempo. El cronómetro comienza cuando `Juego` procesa la primera acción válida que inicia la partida, ya sea descubrir una casilla o colocar o retirar una bandera. La interfaz actualiza la etiqueta del tiempo cada segundo mientras la partida está en curso.

**Atributos:**

- `juego`: el motor del juego, al que se le consultan el tablero, el estado y el tiempo.

- `panel_tablero`: el panel que dibuja el tablero.

- `panel_estado`: el panel que muestra el tiempo, las minas restantes y el estado.

- `fin_partida`: objeto de `FinPartida` que muestra el resultado al terminar.

- `_temporizador_programado`: indica si ya está programada la actualización del reloj, para no programarla dos veces.

**Métodos:**

- `__init__(juego, panel_tablero, panel_estado, master)`: guarda las referencias, crea `FinPartida` y se registra como observador del juego.

- `actualizar(evento)`: recibe un evento del modelo y actualiza la interfaz según de cuál se trate.

- `_actualizar_tablero(mostrar_minas)`: obtiene el tablero del juego y le pide a `PanelTablero` que se actualice. No hace nada si todavía no hay tablero. También envía el parámetro `habilitado`, calculado a partir de `not estado.esta_terminada()`, para deshabilitar los botones cuando termina la partida.

- `_actualizar_estado()`: obtiene el estado, el tiempo y el tablero, calcula las minas restantes (minas totales menos banderas puestas) y le pide a `PanelEstado` que se actualice.

- `_actualizar_reloj()`: mientras la partida está en curso, actualiza el tiempo en el panel de estado y se vuelve a programar para dentro de un segundo; cuando la partida termina, deja de programarse.

**Relación con otras clases:**

Implementa `Observador` y recibe los `EventoJuego` que envía `Juego`, al que además le consulta el tablero, el estado (`EstadoJuego`) y el tiempo. A partir de ellos actualiza `PanelTablero` y `PanelEstado`, y muestra `FinPartida`. Es creada por `VentanaPrincipal`.

### `SelectorDificultad`

**Archivo:**

`SelectorDificultad.py`

**Explicación breve del código:**

Esta clase permite elegir la dificultad mediante un menú. Primero se define una etiqueta para la dificultad y, con `StringVar`, se almacena el valor elegido, con la dificultad fácil como valor por defecto. Después se crea el menú desplegable, y tanto el menú como la etiqueta se colocan en el panel.

Se define un método `_cambiar_dificultad`, que se conecta al menú, y un método `obtener_dificultad`. Cabe aclarar que `NivelesDificultad` es quien define cómo son los niveles según su dificultad: la clase crea un objeto de `NivelesDificultad` para llenar el menú con los nombres de los niveles y para obtener la configuración del nivel elegido. Al elegir una opción, guarda la nueva dificultad en el panel de estado (para que el botón de reinicio use esa misma dificultad) y le pide al controlador una nueva partida.

**Atributos:**

- `controlador`: el controlador al que se le pide una nueva partida.

- `panel_estado`: el panel de estado, al que se le informa de la dificultad elegida.

- `niveles`: objeto de `NivelesDificultad` con los niveles disponibles.

- `etiqueta`: etiqueta que muestra el texto "Dificultad:".

- `seleccion`: `StringVar` que almacena el nombre del nivel elegido, con el nivel fácil como valor inicial.

- `menu`: menú desplegable con los nombres de los niveles.

**Métodos:**

- `__init__(master, controlador, panel_estado)`: crea la etiqueta, la variable de selección y el menú, y los coloca en el panel.

- `_cambiar_dificultad(nombre)`: se ejecuta al elegir una opción del menú. Obtiene la configuración del nivel, se la pasa al panel de estado y le pide al controlador una nueva partida.

- `obtener_dificultad()`: devuelve la configuración del nivel que está seleccionado.

- `aplicar_tema(tema)`: modifica los colores y estilos del panel, la etiqueta y el menú desplegable según el tema visual recibido.

**Relación con otras clases:**

Depende de `NivelesDificultad`, que define los niveles disponibles y entrega la configuración de cada uno, de `PanelEstado` (a quien le informa la dificultad), del controlador (a quien le pide la nueva partida) y de `StringVar` y `OptionMenu` de Tkinter. Se coloca dentro de `VentanaPrincipal`.

Recibe los colores del tema seleccionado desde `VentanaPrincipal`.

### `FinPartida`

**Archivo:**

`FinPartida.py`

**Explicación breve del código:**

Esta clase muestra gráficamente el resultado de una partida. Genera una segunda ventana que, según si ganaste o perdiste, muestra el mensaje "¡Felicidades! Has ganado." o "¡Has perdido! Intentalo de nuevo.", y debajo el tiempo final en formato minutos:segundos (`MM:SS`). La ventana no permite cambiar su tamaño e incluye un botón con el texto "Aceptar", que al oprimirse destruye la ventana. Mientras permanece abierta bloquea temporalmente la ventana principal mediante `grab_set()`. Al cerrarla, el tablero continúa deshabilitado, pero se puede reiniciar la partida o seleccionar otra dificultad.

**Atributos:**

- `master`: la ventana principal, de la que depende la ventana secundaria que se crea.

**Métodos:**

- `__init__(master)`: guarda la ventana principal.

- `mostrar(victoria, tiempo)`: crea la ventana secundaria (`Toplevel`) con el título "Fin de la partida", elige el mensaje según si hubo victoria o derrota y muestra el mensaje, el tiempo final y el botón "Aceptar". También obtiene los colores del tema seleccionado, utiliza `divmod()` para mostrar el tiempo en minutos y segundos y utiliza `grab_set()` para bloquear temporalmente la interacción con la ventana principal hasta cerrar el mensaje. Al cerrar el aviso, el tablero sigue deshabilitado porque `PresentadorJuego` ya lo actualizó con `habilitado=False`; las demás opciones de la ventana principal, como reiniciar o cambiar la dificultad, siguen disponibles.

**Relación con otras clases:**

Utiliza `Toplevel`, `Label` y `Button` de Tkinter. Es creada y utilizada por `PresentadorJuego`, que llama a `mostrar` cuando recibe los eventos de victoria o derrota.

Tambien utiliza el atributo `tema_actual` de `VentanaPrincipal` para obtener los colores de la ventana.


### `VentanaPrincipal`

**Archivo:**

`VentanaPrincipal.py`

**Explicación breve del código:**

Esta clase crea la ventana principal: le coloca el título "Buscaminas", define su tamaño (900x650) y permite cambiarlo. Aquí se crean los elementos que conforman el juego y que se definieron en las clases anteriores (`PanelEstado`, `SelectorDificultad`, `PanelTablero` y `PresentadorJuego`), y se colocan en la ventana: el selector de dificultad y el panel de estado arriba, y el tablero debajo. Después se obtiene y almacena la dificultad inicial y, finalmente, se inicia la partida.

**Atributos:**

- `controlador`: el controlador que se les pasa a los paneles y al selector.

- `juego`: el motor del juego, que se le pasa al presentador.

- `panel_estado`: panel con el tiempo, las minas restantes, el estado y el botón de reinicio.

- `selector_dificultad`: menú para elegir la dificultad.

- `panel_tablero`: panel que dibuja el tablero.

- `presentador`: objeto de `PresentadorJuego` que actualiza la interfaz cuando cambia el modelo.

- `tema_actual`: almacena el tema visual seleccionado.

- `boton_reiniciar`: referencia al botón de reinicio creado en PanelEstado.

- `barra`: contenedor superior donde se colocan el título y el botón de reinicio.

- `titulo`: etiqueta que muestra el nombre del juego.

- `opciones`: contenedor donde se organizan los selectores de dificultad y tema.

- `nombre_tema`: variable que almacena el nombre del tema seleccionado.

- `selector_tema`: menú que permite elegir el tema visual.

- `etiqueta_tema`: etiqueta que identifica el selector de tema.

- `modos`: contenedor donde se colocan los botones para elegir el modo de interacción.

- `boton_descubrir`: botón para seleccionar el modo de descubrir casillas.

- `boton_bandera:` botón para seleccionar el modo de colocar banderas

**Métodos:**

- `__init__(controlador, juego)`: configura la ventana, crea y coloca los componentes, guarda la dificultad inicial en el panel de estado y le pide al controlador la primera partida. Tambien establece un tamaño minimo para la ventana de 640x480, obtiene el tema predeterminado, crea los selectores y los botones del modo de juego y aplica los colores a los componentes antes de iniciar la partida.

 - `cambiar_tema(nombre)`: obtiene el tema seleccionado mediante `obtener_tema(nombre)`, actualiza la variable que almacena su nombre y llama a `aplicar_tema()` para actualizar los colores de la interfaz.

 - `aplicar_tema()`: aplica los colores del tema actual a la ventana principal, sus contenedores, etiquetas y botones. También solicita a PanelEstado, SelectorDificultad y PanelTablero que apliquen el mismo tema. Finalmente, actualiza la apariencia de los botones según el modo de interacción seleccionado.

 - `_cambiar_modo(bandera)`: cambia el modo de interacción del tablero mediante `establecer_modo()` de PanelTablero. Si bandera es verdadero, se selecciona el modo de colocar banderas; si es falso, se selecciona el modo de descubrir casillas. También actualiza los colores de los botones para indicar cuál modo está seleccionado.

**Relación con otras clases:**

Hereda de `tk.Tk`. Depende de `PanelEstado`, `SelectorDificultad`, `PanelTablero` y `PresentadorJuego`, que crea y coloca en la ventana, y recibe el controlador y el juego para pasárselos a esos componentes. Es utilizada por `Main`.

Utiliza tambien `Temas.py` para obtener los colores y los nombres de los temas disponibles, desde esta clase se cambia el tema de los demas componentes de la interfaz.


### `Main`

**Archivo:**

`Main.py`

**Explicación breve del código:**

Es el punto de arranque del programa. Primero construye los componentes del modelo: con `ColocacionAleatoria()` define la estrategia de colocación de minas, crea el constructor del tablero (al que se le pasa la estrategia como parámetro), la expansión de casillas vacías, el temporizador, el evaluador de victoria y el juego. Después crea el controlador, crea la ventana principal y, finalmente, inicia la aplicación.

En resumen, crea las piezas, las conecta y muestra la ventana.

**Atributos:**

- No tiene atributos propios.

**Métodos:**

- `main()`: crea los componentes del modelo, el controlador y la ventana principal, y arranca la aplicación.

**Relación con otras clases:**

Depende de `ColocacionAleatoria`, `ConstructorTablero`, `CasillasVacias`, `Temporizador`, `EvaluadorVictoria`, `Juego`, `ControladorJuego` y `VentanaPrincipal`, que crea y conecta entre sí.


### `ConfiguracionDificultad`

**Archivo:**

`ConfiguracionDificultad.py`

**Explicación breve del código:**

Esta clase describe un nivel de dificultad: el tamaño del tablero, la cantidad de minas y un nombre. Está definida con `dataclass` en modo inmutable (`frozen=True`), así que una vez creada no se puede modificar, y un nivel no puede cambiar a mitad de una partida.

Al crearse, revisa que las filas, las columnas y las minas sean enteros (los booleanos no cuentan) y mayores o iguales a 1, que el nombre sea un texto no vacío y que haya menos minas que casillas, porque si hubiera una mina en cada casilla no habría forma de ganar. No genera ningún tablero: solo guarda y valida datos.

**Atributos:**

- `filas`: número de filas del tablero.

- `columnas`: número de columnas del tablero.

- `minas`: cantidad de minas del nivel.

- `nombre`: nombre del nivel (por ejemplo, "Facil").

**Métodos:**

- `__post_init__()`: se ejecuta al crear la configuración y valida los datos. Lanza `TypeError` si los números no son enteros o el nombre no es texto, y `ValueError` si algún número es menor que 1, el nombre está vacío o las minas no son menos que las casillas.

**Relación con otras clases:**

No depende de otras clases del proyecto. La guardan `NivelesDificultad` en su catálogo y `Juego` como dificultad actual, y la utiliza `ConstructorTablero` para saber qué tablero armar. También la usan `SelectorDificultad` y `PanelEstado`.

### `NivelesDificultad`

**Archivo:**

`NivelesDificultad.py`

**Explicación breve del código:**

Esta clase es el catálogo de niveles disponibles. Al crearse, guarda en un diccionario los tres niveles del Buscaminas clásico: Fácil (9x9 con 10 minas), Medio (16x16 con 40 minas) y Difícil (16x30 con 99 minas). El nombre del nivel es la clave, y la configuración es el valor.

Permite consultar un nivel por su nombre, listar todos los niveles y registrar un nivel personalizado. Si se intenta registrar un nombre que ya existe, lo rechaza en lugar de sobrescribirlo, para no reemplazar por accidente los niveles obligatorios.

**Atributos:**

- `FACIL`, `MEDIO` y `DIFICIL`: constantes con los nombres de los niveles por defecto. La interfaz debe usarlas en vez de escribir los nombres a mano.

- `_niveles`: diccionario que relaciona el nombre de cada nivel con su `ConfiguracionDificultad`.

**Métodos:**

- `__init__()`: crea el diccionario y guarda los tres niveles por defecto.

- `obtener(nombre)`: devuelve la configuración del nivel con ese nombre. Lanza `ValueError` si no existe.

- `listar()`: devuelve una lista nueva con todos los niveles. Es una copia, así que quien la reciba no puede modificar el catálogo.

- `registrar(configuracion)`: agrega un nivel personalizado. Lanza `ValueError` si ya hay un nivel con ese nombre.

**Relación con otras clases:**

Depende de `ConfiguracionDificultad`, que es lo que guarda. Es utilizada por `SelectorDificultad`, que llena el menú con los nombres de los niveles y obtiene la configuración elegida.

### `ColocacionMinas`

**Archivo:**

`ColocacionMinas.py`

**Explicación breve del código:**

Esta clase abstracta define el contrato del patrón Strategy para colocar minas. Hereda de `ABC` y declara un único método abstracto, `colocar_minas`, sin lógica. Cada subclase decide cómo elegir dónde van las minas (al azar, en posiciones fijas para pruebas, etc.) y quien la usa no tiene que cambiar.

Así, para agregar una nueva forma de colocar minas basta con crear otra clase que herede de ésta, sin modificar `ConstructorTablero`.

**Atributos:**

- No tiene atributos propios.

**Métodos:**

- `colocar_minas(tablero, cantidad_minas, excluidas=frozenset())`: método abstracto que coloca `cantidad_minas` minas en el tablero sin usar las coordenadas incluidas en `excluidas`. El valor predeterminado es un conjunto vacío. No devuelve nada. Cada subclase debe implementarlo.

**Relación con otras clases:**

Depende de `Tablero` para el tipo del parámetro. Es heredada por `ColocacionAleatoria` (y por `ColocacionFija` en las pruebas) y la usa `ConstructorTablero`, que recibe una estrategia sin saber cuál es.

### `ColocacionAleatoria`

**Archivo:**

`ColocacionAleatoria.py`

**Explicación breve del código:**

Esta clase es la estrategia concreta que coloca las minas al azar, sin repetir casillas. Primero arma la lista de coordenadas disponibles (todas las del tablero menos las excluidas), valida la cantidad pedida y elige las posiciones con `random.sample`, que no repite elementos. Después, para cada coordenada elegida, obtiene la casilla del tablero y le coloca una mina.

Las coordenadas excluidas son las que `Juego` protege en el primer clic (la casilla pulsada y sus vecinas), para que ese primer clic siempre sea seguro. La clase supone un tablero sin minas, que es lo que entrega `ConstructorTablero`. No calcula los números de las casillas vecinas: eso lo hace `ConstructorTablero`.

**Atributos:**

- No tiene atributos propios.

**Métodos:**

- `colocar_minas(tablero, cantidad_minas, excluidas=frozenset())`: elige `cantidad_minas` casillas distintas al azar, fuera de las excluidas, y les pone una mina. Lanza `ValueError` si la cantidad es menor que 1, no es menor que el total de casillas o no cabe en las coordenadas disponibles.

**Relación con otras clases:**

Hereda de `ColocacionMinas`. Depende de `Tablero` (para sus coordenadas y casillas), de `Coordenada` y de `Casilla` (para colocar la mina), y del módulo `random`. La crea `Main` y se la pasa a `ConstructorTablero`.

### `ConstructorTablero`

**Archivo:**

`ConstructorTablero.py`

**Explicación breve del código:**

Esta clase construye un tablero listo para jugar a partir de una configuración de dificultad. Recibe la estrategia de colocación al crearse, así que para cambiar cómo se colocan las minas basta con pasarle otra estrategia.

Su método `construir` hace tres cosas: crea un `Tablero` con las filas y columnas de la configuración, le pide a la estrategia que coloque las minas, y recorre cada coordenada del tablero para contar cuántas de sus casillas vecinas tienen mina y guardar ese número en la casilla. Los bordes y las esquinas se resuelven solos, porque `Tablero` solo devuelve las vecinas que están dentro del tablero.

**Atributos:**

- `_estrategia`: la estrategia de colocación de minas (`ColocacionMinas`) que se usa para construir los tableros.

**Métodos:**

- `__init__(estrategia)`: guarda la estrategia de colocación.

- `construir(configuracion, excluidas=frozenset())`: crea el tablero, coloca las minas fuera de las coordenadas excluidas y calcula las minas vecinas de cada casilla. El valor predeterminado de `excluidas` es un conjunto vacío. Devuelve el tablero.

**Relación con otras clases:**

Depende de `ColocacionMinas` (que recibe en el constructor), de `ConfiguracionDificultad` (que recibe en `construir`) y de `Tablero` y `Casilla`, que crea y rellena. Es creada por `Main` y utilizada por `Juego` cada vez que empieza una partida y en el primer clic.

### `EvaluadorVictoria`

**Archivo:**

`EvaluadorVictoria.py`

**Explicación breve del código:**

Esta clase decide si el jugador ya ganó. Según las reglas, hay victoria cuando todas las casillas sin mina están descubiertas, sin importar si se pusieron banderas. En lugar de recorrer el tablero, compara dos números que `Tablero` ya calcula: las casillas descubiertas y las casillas seguras (el total menos las minas).

No revisa la derrota: `Juego` termina la partida en cuanto se descubre una mina, antes de llamar al evaluador.

**Atributos:**

- No tiene atributos propios.

**Métodos:**

- `hay_victoria(tablero)`: devuelve `True` si las casillas descubiertas son iguales a las casillas sin mina, y `False` en cualquier otro caso. `False` no significa derrota, sino que la partida sigue.

**Relación con otras clases:**

Depende de `Tablero`, del que lee `total_descubiertas`, `total_casillas` y `total_minas`. La crea `Main` y la usa `Juego` después de cada casilla descubierta.

### `Temporizador`

**Archivo:**

`Temporizador.py`

**Explicación breve del código:**

Esta clase cuenta los segundos de la partida en un hilo secundario, para no bloquear la interfaz. El hilo es un `daemon`, así que no impide cerrar el programa, y usa un `threading.Event` como bandera para detenerse. El ciclo espera un segundo con `wait(1)` y suma 1; si alguien llama a `detener()`, la espera termina al instante y el hilo se acaba.

`iniciar()` revisa si ya hay un hilo vivo para no crear dos y contar el doble. `detener()` conserva el tiempo, que se muestra al ganar o perder, y `reiniciar()` lo pone en 0 y lo deja detenido, listo para que la siguiente partida lo inicie con la primera acción válida. Existe una limitación de concurrencia: como `reiniciar()` no espera (`join()`) a que termine el hilo anterior, si se reinicia justo mientras ese hilo está sumando o todavía está terminando, podría producirse una suma adicional o la nueva llamada a `iniciar()` podría encontrar todavía vivo el hilo anterior y no crear uno nuevo. Por eso no debe afirmarse que esta condición sea imposible en el uso normal.

**Atributos:**

- `_segundos`: segundos contados hasta el momento.

- `_parar`: `threading.Event` que sirve de bandera para pedirle al hilo que se detenga.

- `_hilo`: el hilo que está contando, o `None` si todavía no se ha iniciado.

**Métodos:**

- `__init__()`: pone el tiempo en 0 y crea la bandera.

- `_contar()`: es el trabajo del hilo; suma 1 cada segundo hasta que se pida detenerse.

- `iniciar()`: empieza a contar. Si ya está contando, no hace nada.

- `detener()`: deja de contar y conserva el tiempo transcurrido.

- `reiniciar()`: pone el tiempo en 0 y lo deja detenido.

- `obtener_tiempo()`: devuelve los segundos contados.

**Relación con otras clases:**

Depende del módulo `threading`. La crea `Main` y la usa `Juego`, que la inicia con la primera jugada, la detiene al ganar o perder y la reinicia en cada partida nueva. La interfaz no la usa directamente: `PresentadorJuego` le pide el tiempo a `Juego` cada segundo con `after`. El contador se inicia con la primera acción válida que hace que `Juego` pase de `SIN_INICIAR` a `EN_CURSO`, incluida la colocación o retirada de una bandera.

### `EstadoJuego`

**Archivo:**

`EstadoJuego.py`

**Explicación breve del código:**

Utilizamos un enumerado para guardar los posibles estados de la partida, tambien agregamos un metodo para saber si la partida ya termino y asi no tener que estar comparando los estados de victoria y derrota cada vez que necesitemos comprobarlo

**Atributos:**

- `SIN_INICIAR`: la partida todavia no ha comenzado
- `EN_CURSO`: la partida ya comenzo
- `GANADA`: el jugador gano la partida
- `PERDIDA`: el jugador perdio la partida

**Métodos:**

- `esta_terminada()`: devuelve `True` si la partida se encuentra en el estado `GANADA` o `PERDIDA`, de lo contrario devuelve `False`

**Relación con otras clases:**

La utilizan `Juego` y `PresentadorJuego` para consultar el estado de la partida


### `EventoJuego`

**Archivo:**

`EventoJuego.py`

**Explicación breve del código:**

Al igual que en `EstadoJuego` utilizamos un enumerado, pero en este caso para guardar los eventos que necesitamos comunicar a los observadores conforme ocurren cosas en la partida

**Atributos:**

- `NUEVA_PARTIDA`: se creo una nueva partida
- `PARTIDA_INICIADA`: comenzo la partida
- `CASILLA_DESCUBIERTA`: se descubrieron una o varias casillas
- `BANDERA_MODIFICADA`: se coloco o retiro una bandera
- `VICTORIA`: el jugador gano
- `DERROTA`: el jugador perdio

**Métodos:**

No tiene metodos

**Relación con otras clases:**

Es utilizada por `Juego`, `Observador` y `PresentadorJuego` para comunicar e identificar los eventos de la partida


### `Observador`

**Archivo:**

`Observador.py`

**Explicación breve del código:**

Creamos una clase abstracta con un metodo que deben tener las clases que quieran recibir los eventos de `Juego`, de esta forma `Juego` no necesita saber que hace cada observador con los eventos que recibe

**Atributos:**

No tiene atributos propios.

**Métodos:**

- `actualizar(evento)`: recibe un evento, las clases que hereden de `Observador` deben implementar este metodo

**Relación con otras clases:**

Es utilizada por `Juego` para notificar los eventos, `PresentadorJuego` hereda de esta clase para poder recibirlos


### `Juego`

**Archivo:**

`Juego.py`

**Explicación breve del código:**

Se encarga de manejar las acciones de la partida pero utiliza las clases de los demas para cosas como construir el tablero, expandir las casillas, contar el tiempo y saber si el jugador gano

Tambien se encarga de hacer las validaciones antes de realizar una jugada y de notificar a los observadores conforme va cambiando la partida

**Atributos:**

- `estado`: guarda el estado actual de la partida
- `observadores`: lista de los observadores registrados
- `tablero`: guarda el tablero actual
- `dificultad`: guarda la dificultad seleccionada
- `minas_colocadas`: indica si ya se colocaron las minas definitivas del tablero
- `constructor_tablero`: se utiliza para construir el tablero
- `expansion`: se utiliza para expandir las casillas vacias
- `temporizador`: se encarga de contar el tiempo
- `evaluador_victoria`: se utiliza para saber si el jugador gano.

**Métodos:**

- `__init__(constructor_tablero, expansion, temporizador, evaluador_victoria)`: inicializa los atributos y guarda los objetos que va a utilizar durante la partida

- `obtener_estado()`: devuelve el estado de la partida

- `obtener_tablero()`: devuelve el tablero actual

- `obtener_tiempo()`: consulta el tiempo transcurrido en el temporizador

- `agregar_observador(observador)`: agrega un observador si todavia no se encuentra en la lista

- `eliminar_observador(observador)`: elimina un observador si se encuentra en la lista

- `notificar_observadores(evento)`: recorre una copia de la lista de observadores y llama al metodo `actualizar()` de cada uno

- `nueva_partida(dificultad)`: crea un tablero con la dificultad recibida, reinicia el temporizador, restablece el estado del juego y notifica que se creo una nueva partida

- `_jugada_valida(coordenada)`: comprueba que exista un tablero, que la partida no haya terminado y que la coordenada se encuentre dentro del tablero

- `_colocar_minas(coordenada)`: reconstruye el tablero evitando colocar minas en la primera casilla que se descubre y sus vecinas; también conserva las banderas que ya se habían colocado. Si no hay suficiente espacio para colocar todas las minas fuera de esa zona, vuelve a construirlo protegiendo solamente la primera casilla.

- `_iniciar_partida()`: si la partida todavía no ha comenzado, inicia el temporizador, cambia el estado y notifica que comenzó la partida. Se llama tanto al descubrir una casilla como al colocar o retirar una bandera; por eso la primera acción válida inicia el tiempo.

- `descubrir_casilla(coordenada)`: comprueba que se pueda descubrir la casilla, coloca las minas definitivas si es necesario, descubre las casillas correspondientes y comprueba si el jugador gano o perdio

- `alternar_bandera(coordenada)`: comprueba que se pueda modificar la bandera, inicia la partida si es necesario, coloca o retira la bandera y notifica el cambio

- `_finalizar_partida(estado)`: detiene el temporizador, cambia el estado de la partida y notifica si el jugador gano o perdio

**Relación con otras clases:**

Utiliza `EstadoJuego`, `EventoJuego` y `Observador`, tambien utiliza `ConstructorTablero`, `CasillasVacias`, `Temporizador` y `EvaluadorVictoria` para realizar las diferentes acciones de la partida

`ControladorJuego` le comunica las acciones del jugador y `PresentadorJuego` consulta la informacion que necesita mostrar en la interfaz


### `ControladorJuego`

**Archivo:**

`ControladorJuego.py`

**Explicación breve del código:**

Sirve para comunicar lo que hace el jugador en la interfaz a `Juego`

**Atributos:**

- `juego`: guarda la instancia de `Juego`

**Métodos:**

- `__init__(juego)`: recibe y guarda la instancia de `Juego`

- `nueva_partida(dificultad)`: le pide a `Juego` que cree una partida con la dificultad recibida

- `clic_izquierdo(fila, columna)`: crea una coordenada y llama al metodo `descubrir_casilla()` de `Juego`

- `clic_derecho(fila, columna)`: crea una coordenada y llama al metodo `alternar_bandera()` de `Juego`

**Relación con otras clases:**

Utiliza `Juego`, `Coordenada` y `ConfiguracionDificultad`, las clases de la interfaz lo utilizan para comunicar las acciones del jugador


### `Temas`

**Archivo:**

`Temas.py`

**Explicación breve del código:**

Guarda las paletas de colores y da una forma de consultarlas, utilizamos las mismas claves para los tres temas para que se puedan cambiar los colores que utiliza la interfaz 

**Constantes:**

- `TEMA_PREDETERMINADO`: guarda el nombre del tema que se utiliza al abrir el juego
- `TEMAS`: diccionario que guarda los colores de los tres temas, oscuro, pastel y verde

Cada tema contiene las siguientes claves:

- `fondo_ventana`: color de fondo de la ventana
- `fondo_panel`: color de los paneles
- `texto`: color principal del texto
- `texto_secundario`: color del texto secundario
- `acento`: color para resaltar algunos componentes
- `boton`: color de los botones
- `boton_hover`: color de los botones cuando estan activos
- `casilla_cubierta`: color de las casillas cubiertas
- `casilla_descubierta`: color de las casillas descubiertas
- `casilla_borde`: color contemplado para los bordes de las casillas
- `mina`: color del simbolo de las minas
- `fondo_mina`: color de fondo de las minas visibles
- `bandera`: color de las banderas
- `victoria`: color utilizado al ganar
- `derrota`: color utilizado al perder
- `numeros`: diccionario con los colores de los numeros del 1 al 8

**Funciones:**

- `obtener_tema(nombre)`: devuelve los colores del tema solicitado, si no recibe un nombre devuelve el tema predeterminado

- `listar_temas()`: devuelve una lista con los nombres de los temas disponibles

**Relación con otras clases:**

Es utilizado por las clases de la vista para obtener los colores de la interfaz, `VentanaPrincipal` se encarga de guardar el tema seleccionado y comunicarlo a los demas componentes
