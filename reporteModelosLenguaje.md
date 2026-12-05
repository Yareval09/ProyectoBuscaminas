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

- Los patrones propuestos y su justificación: Strategy para colocar minas, Observer para avisar a la vista, State para los estados de casilla y de partida, Builder para armar el tablero y Facade para el motor (`Juego`).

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

Se ejecutaron con `python3 -m unittest discover -s tests -t . -v`.

*completar: resultado de la ejecución y qué se corrigió si algo falló.*







----------------------------------------------------------------------------------------------------------------------------------------------------------

## Casos en que el modelo de lenguaje se equivocó

1. **Nombres de métodos que no existían.** El resumen del proyecto y la primera respuesta del modelo usaban `obtener_casilla` y `esta_descubierta()` como método. En el código real es `tablero.casilla(...)`, y `esta_descubierta` es una propiedad (sin paréntesis). Se detectó al leer `Tablero.py` y `Casilla.py`.

2. **Temporizador sin hilo (Copilot).** El esqueleto autocompletado solo cambiaba una bandera: `iniciar()` nunca creaba un hilo, así que el reloj no contaba. Se detectó al revisar el código y se confirmó con la prueba a mano.

3. **Nombre de clase presentado como obligatorio.** El modelo insistió en `EstrategiaColocacionMinas`, que viene del resumen del equipo. Se revisó el PDF del profesor, que no lo exige, y se dejó `ColocacionMinas`, que es el nombre acordado por el equipo.




--------------------------------------------------------------------------------------------------------------------

## Explicación código

### `Coordenada`

**Archivo:**

`coordenada.py`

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

Solo cambia de estado: cuando se descubre una casilla con mina. 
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

- `expandir(tablero, origen)`: descubre la casilla `origen` y propaga la revelación si corresponde. Devuelve la lista de coordenadas descubiertas, con `origen` como primera. Si `origen` no se puede descubrir (tiene bandera o ya estaba descubierta), no cambia nada y devuelve una lista vacía. Lanza `IndexError` si `origen` está fuera del tablero.

**Relación con otras clases:**

Depende de `Tablero` para obtener las casillas y sus vecinas, de `Coordenada` para identificar posiciones y de `deque` para la cola de casillas pendientes. Usa también los métodos de `Casilla` (`puede_descubrirse`, `descubrir`, `es_vacia` y `tiene_mina`). Es utilizada por `Juego`, que la llama cada vez que el jugador descubre una casilla.

### `PanelTablero`

**Archivo:**

`PanelTablero.py`

**Explicación breve del código:**

Esta clase dibuja el tablero y detecta los clics del ratón. Su método `actualizar_tablero` inicia con `mostrar_minas=False` y `habilitado=True`, porque al principio no se muestran las minas y se puede hacer clic en cualquier casilla.

Para crear la cuadrícula se usa el método `_crear_botones`. Con dos ciclos `for`, crea un botón en cada posición del tablero; nosotros definimos su tamaño y su letra, y les asociamos eventos para detectar cuándo se oprimen, con `clic_izquierdo` y con un método específico para el clic derecho.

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

- `__init__(master, controlador)`: crea el panel y guarda el controlador.

- `actualizar_tablero(tablero, mostrar_minas, habilitado)`: actualiza el texto, color  y el estado de cada botón según las casillas del tablero.

- `_crear_botones(filas, columnas)`: crea un botón por cada posición del tablero y asocia los eventos de clic.

- `_obtener_texto(casilla, mostrar_minas)`: determina qué texto aparece en una casilla según si tiene mina, bandera o está cubierta.

- `_obtener_colores(casilla, mostrar_minas)`: determina los colores de fondo y texto de cada casilla.

- `_clic_derecho(evento, fila, columna)`: avisa al controlador de que se pulsó el botón derecho.

- `_coordenada(fila, columna)`: convierte los índices en una `Coordenada` del modelo.

- `aplicar_tema(tema)`: aplica los colores y estilos del tema visual.

- `_ajustar_tamano(evento)`: ajusta el tamaño y la distribución del tablero cuando cambia el tamaño del panel.

- `_clic_izquierdo(fila, columna)`: comprueba si el tablero está habilitado. Si está seleccionado el modo bandera, avisa al controlador mediante `clic_derecho`; de lo contrario, utiliza `clic_izquierdo`.

- `establecer_modo(bandera)`: establece si está seleccionado el modo de colocar banderas.


**Relación con otras clases:**

Depende del controlador, al que avisa de los clics, y de `Tablero`, `Casilla` y `Coordenada` para leer lo que debe mostrar. Es utilizada por `PresentadorJuego`, que la actualiza cuando cambia el modelo, y se coloca dentro de `VentanaPrincipal`.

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

- `__init__(master, controlador, barra_reinicio=None)` : crea el panel, las etiquetas, las tarjetas y el botón de reinicio, además de organizar los elementos y aplicar el tema visual.
- `establecer_dificultad(dificultad)`: almacena la dificultad.

- `actualizar_estado(estado, tiempo, minas_restantes)`: actualiza las etiquetas de estado, tiempo y minas restantes.

- `_reiniciar()`: se comunica con el controlador para iniciar una nueva partida.

- `aplicar_tema(tema)`: aplica los colores y estilos del tema visual a los elementos del panel.

- `_color_estado()`: determina el color del indicador según el estado actual de la partida.

**Relación con otras clases:**

Depende del controlador, al que le pide una nueva partida. Es actualizada por `PresentadorJuego` y se coloca dentro de `VentanaPrincipal`.

### `PresentadorJuego`

**Archivo:**

`PresentadorJuego.py`

**Explicación breve del código:**

Esta clase se encarga de recibir las notificaciones del modelo y, según el evento recibido, actualizar el tablero, la información de la partida y el cronómetro, o mostrar la pantalla de victoria o derrota.

Esto se hace con varios `if` y `elif` que, según el evento, actualizan el tablero o el estado. Hay casos particulares en los eventos `VICTORIA`, `DERROTA` y `PARTIDA_INICIADA`: en los dos primeros hay que tener en cuenta el estado de victoria o derrota, y en el último se programa la actualización del cronómetro para que se ejecute cada segundo.

Al crearse, la clase se registra a sí misma como observador del juego y crea la ventana de fin de partida (`FinPartida`). En el evento `DERROTA` el tablero se actualiza mostrando todas las minas, y tanto en `VICTORIA` como en `DERROTA` se muestra la ventana final con el tiempo. El cronómetro comienza en la primera jugada y no cuando se abre el panel, y se sigue actualizando cada segundo mientras la partida está en curso.

**Atributos:**

- `juego`: el motor del juego, al que se le consultan el tablero, el estado y el tiempo.

- `panel_tablero`: el panel que dibuja el tablero.

- `panel_estado`: el panel que muestra el tiempo, las minas restantes y el estado.

- `fin_partida`: objeto de `FinPartida` que muestra el resultado al terminar.

- `_temporizador_programado`: indica si ya está programada la actualización del reloj, para no programarla dos veces.

**Métodos:**

- `__init__(juego, panel_tablero, panel_estado, master)`: guarda las referencias, crea `FinPartida` y se registra como observador del juego.

- `actualizar(evento)`: recibe un evento del modelo y actualiza la interfaz según de cuál se trate.

- `_actualizar_tablero(mostrar_minas)`: obtiene el tablero del juego y le pide a `PanelTablero` que se actualice. No hace nada si todavía no hay tablero.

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

### `FinPartida`

**Archivo:**

`FinPartida.py`

**Explicación breve del código:**

Esta clase muestra gráficamente el resultado de una partida. Genera una segunda ventana que, según si ganaste o perdiste, muestra el mensaje "¡Felicidades! Has ganado." o "¡Has perdido! Intentalo de nuevo.", y debajo el tiempo final en segundos. La ventana no permite cambiar su tamaño e incluye un botón con el texto "Aceptar", que al oprimirse destruye la ventana.

**Atributos:**

- `master`: la ventana principal, de la que depende la ventana secundaria que se crea.

**Métodos:**

- `__init__(master)`: guarda la ventana principal.

- `mostrar(victoria, tiempo)`: crea la ventana secundaria (`Toplevel`) con el título "Fin de la partida", elige el mensaje según si hubo victoria o derrota y muestra el mensaje, el tiempo final y el botón "Aceptar".

**Relación con otras clases:**

Utiliza `Toplevel`, `Label` y `Button` de Tkinter. Es creada y utilizada por `PresentadorJuego`, que llama a `mostrar` cuando recibe los eventos de victoria o derrota.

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

- `__init__(controlador, juego)`: configura la ventana, crea y coloca los componentes, guarda la dificultad inicial en el panel de estado y le pide al controlador la primera partida.

 - `cambiar_tema(nombre)`: obtiene el tema seleccionado mediante `obtener_tema(nombre)`, actualiza la variable que almacena su nombre y llama a `aplicar_tema()` para actualizar los colores de la interfaz.

 - `aplicar_tema()`: aplica los colores del tema actual a la ventana principal, sus contenedores, etiquetas y botones. También solicita a PanelEstado, SelectorDificultad y PanelTablero que apliquen el mismo tema. Finalmente, actualiza la apariencia de los botones según el modo de interacción seleccionado.

 - `_cambiar_modo(bandera)`: cambia el modo de interacción del tablero mediante `establecer_modo()` de PanelTablero. Si bandera es verdadero, se selecciona el modo de colocar banderas; si es falso, se selecciona el modo de descubrir casillas. También actualiza los colores de los botones para indicar cuál modo está seleccionado.

**Relación con otras clases:**

Hereda de `tk.Tk`. Depende de `PanelEstado`, `SelectorDificultad`, `PanelTablero` y `PresentadorJuego`, que crea y coloca en la ventana, y recibe el controlador y el juego para pasárselos a esos componentes. Es utilizada por `Main`.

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

- `colocar_minas(tablero, cantidad_minas, excluidas)`: método abstracto que coloca `cantidad_minas` minas en el tablero sin usar las coordenadas `excluidas`. No devuelve nada. Cada subclase debe implementarlo.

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

- `colocar_minas(tablero, cantidad_minas, excluidas)`: elige `cantidad_minas` casillas distintas al azar, fuera de las excluidas, y les pone una mina. Lanza `ValueError` si la cantidad es menor que 1, no es menor que el total de casillas o no cabe en las coordenadas disponibles.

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

- `construir(configuracion, excluidas)`: crea el tablero, coloca las minas fuera de las coordenadas excluidas y calcula las minas vecinas de cada casilla. Devuelve el tablero.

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

`iniciar()` revisa si ya hay un hilo vivo para no crear dos y contar el doble. `detener()` conserva el tiempo, que se muestra al ganar o perder, y `reiniciar()` lo pone en 0 y lo deja detenido, listo para que la siguiente partida lo inicie con la primera jugada. Limitación conocida: si se reinicia justo mientras el hilo está sumando, podría sumar 1 de más; en el juego no ocurre, porque solo se reinicia entre partidas.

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

Depende del módulo `threading`. La crea `Main` y la usa `Juego`, que la inicia con la primera jugada, la detiene al ganar o perder y la reinicia en cada partida nueva. La interfaz no la usa directamente: `PresentadorJuego` le pide el tiempo a `Juego` cada segundo con `after`.
