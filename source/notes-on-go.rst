Go Language
========================================================================

.. tags:: go, development

.. contents:: Relación de contenidos
    :depth: 3

Sobre Go (Golang)
------------------------------------------------------------------------

:index:`Go` es un lenguaje de programación de sistemas, de código
abierto, desarrollado inicialmente por Google. 

.. admonition:: 

   Aunque el nombre oficial del lenguaje es **Go**, también se le llama
   frecuentemente **Golang**. La razón de esto es que el dominio
   ``go.org`` no estaba disponible y optaron por ``golang.org``, aunque
   ahora mismo la página oficial es `go.dev`_. El uso de ``golang`` se
   sigue usando ampliamente, especialmente a la hora de usar motores de
   búsqueda, ya que `go` es una palabra demasiado común.


El lenguaje Go comenzó como un proyecto interno de Google que se hizo
público en 2009. `Robert Griesemer`_, `Ken Thompson`_ y `Rob Pike`_
diseñaron Go como un lenguaje para programadores profesionales que
desean crear software **confiable, robusto y eficiente**, fácil de
administrar.  Diseñaron Go pensando en la simplicidad, aunque esto
significara que no sería un lenguaje de programación para todos ni para
cualquier propósito.

La siguiente figura muestra los lenguajes de
programación que influyeron directa o indirectamente en Go. Por ejemplo,
su sintaxis se parece a la de `C`_, mientras que el concepto de
paquete se inspira en `Modula-2`_.

.. graphviz::

   digraph foo {
      rankdir=LR;
      "Algol 60" -> "C";
      "Algol 60" -> Pascal;
      Pascal -> "Modula";
      "Modula" -> "Modula-2";
      "Modula-2" -> Oberon;
      Oberon -> "Go";
      "C" -> "Go";
   }


El resultado fue un lenguaje de programación con herramientas y
una biblioteca estándar. Además de su sintaxis y herramientas,
se obtiene una completa biblioteca estándar y un sistema de tipos que
intenta evitar errores comunes, como conversiones de tipo implícitas,
variables sin usar y paquetes sin usar. El compilador de Go detecta la
mayoría de estos errores y se niega a compilar hasta que se corrijan.
Además, el compilador de Go puede encontrar errores más difíciles de
detectar, como condiciones de carrera.


Ventajas de Go
------------------------------------------------------------------------

- Fácil de leer, sintaxis similar a la de `C`_.

- Soporta Unicode

- Tiene recolector automático de basura (*grabage recollector*), por lo
  que no hace falta gestionar la memoria de forma manual.

- Solo tiene 25 palabras reservadas

- Implementación de concurrencia nativa, usando *gorutinas*
  (*goroutines*) y canales (*channels*).

- Amplia librería estándar.

- Librerías de terceros, como `Cobra`_ o `viper`_.

- El código Go es muy predecible y está diseñado para reducir
  al mínimo los efectos paralelos

- Aunque soporta punteros, no permite aritmética con ellos (A menos que
  se use un paquete específico para ello, y que no se recomienda a no
  ser que sepas muy bien lo que estas haciendo).

- Aunque no es orientado a objetos, implementa el concepto de
  *interfaces*, con el que se pueden imitar varios conceptos de OOP
  como polimorfismo, encapsulación o composición (Pero no existe
  clases ni herencia).

- Soporte para variables genéricas.

Uno de los principales objetivos de diseño de Go fue crear un lenguaje
que permitiera escribir código de manera eficiente. Esto implicaba
contar con una sintaxis sencilla y un compilador rápido. Asimismo, llevó
a los creadores de Go a replantearse el formato del código. La mayoría
de los lenguajes ofrecen una gran flexibilidad en cuanto a la
disposición del código; Go, en cambio, no. Al imponer un formato
estándar, resulta mucho más sencillo desarrollar herramientas que
manipulen el código fuente. Esto simplifica el compilador y facilita la
creación de herramientas ingeniosas para la generación de código.

Existe también una ventaja adicional. Históricamente, los
desarrolladores han perdido cantidades ingentes de tiempo en disputas
sobre el formato. Dado que Go establece una forma estándar de dar
formato al código, sus desarrolladores evitan discusiones sobre cuál es
el «estilo de llaves» correcto o si deben utilizarse tabulaciones o
espacios. Por ejemplo, los programas en Go emplean tabulaciones para la
sangría, y se considera un **error de sintaxis si la llave de apertura
no se encuentra en la misma línea que la declaración o el comando que da
inicio al bloque**.

Entre las herramientas de desarrollo de Go, se incluye el sub-comando
``fmt``, que reformatea el código para que ser ajuste al estándar.
Arregla la indentación, alinea los campos en estructuras e incluye
espacios alrededor de los operadores, si fuera necesario.


La regla de inserción de puntos y comas
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Al igual que C or Java, Go requiere un símbolo de punto y coma ``;`` al
final de cada sentencia. Sin embargo, al escribir código Go, no es
necesario ponerlos, lo hace el propio compilador, siguiendo una
sencillas regla:

Si el último *token* antes de un salto de línea es:

    Un identificador (lo que incluye palabras como ``int`` o ``float64``)

    Un valor literal como un número o una cadena de texto

    Cualquiera de los siguientes *tokens*: ``break``, ``continue``,
    ``fallthrough``, ``return``, ``++``, ``--``, ``)`` o ``}``

    El *lexer* automáticamente añade un punto y coma.

Con esta regla, es más fácil entender porqué poder un paréntesis en un
sitio incorrecto puede romper el código. Si escribimos código como este:

.. code:: go

    func main()
    {
        fmt.Println("Hello, world!")
    }

La regla ve el carácter ``)`` al final de la primera línea y produce:

.. code:: go

    func main();
    {
        fmt.Println("Hello, world!");
    };

Que no es código Go válido. Tenemos que escribirlo así:

.. code:: go

    func main() {
        fmt.Println("Hello, world!")
    }


Cómo usar la documentación y ayuda de Go (``go doc``)
------------------------------------------------------------------------

Go incluye una gran cantidad de herramientas que facilitan la vida del
programador. Dos de estas herramientas son el subcomando `go doc` y la
utilidad `godoc`, que permiten consultar la documentación de las
funciones y paquetes de Go sin necesidad de conexión a Internet.

El comando ``go doc`` se ejecuta como una aplicación de línea de
comandos normal que muestra su salida en la terminal. Es similar al
comando `man(1)` de UNIX, pero solo para funciones y paquetes de Go.
Por lo tanto, para obtener información sobre la función `Printf()` del
paquete `fmt`, ejecuta el siguiente comando:

.. code:: shell

    $ go doc fmt.Printf

Tambien se puede obtener información de todo el módulo `fmt``:

.. code:: shell

    $ go doc fmt

Para usar godoc:

.. code::

    $ godoc -http :8910

Y abrir un *browser* apuntando a <http://localhost:8910/>. Obviamente se
puede elegir otro puerto sin problema. Si no se especifica ningún
puerto, se usa el :math:`6060`.

Hola, Mundo en Go
------------------------------------------------------------------------

El siguiente código es el ejemplo del típico programa *hola, mundo* en
Go:

.. code:: go

    package main

    import ("fmt")

    func main() {
        fmt.Println("Hello, Word!")
        }

Si hemos guardado el fichero anterior como ``hola-mundo.go``, podemos
compilarlo y ejecutarlo con:

.. code:: shell

    $ go run hola-mundo.go

Veremos que la primera vez tarda un poco, porque tiene que compilar el
ejecutable, pero la siguiente ejecución es mucho más rápida.

.. note:: Nótese que el comando ``go run``, aparentemente, no ha creado
   ningun fichero ejecutable. Esto es porque el ejecutable es
   efectivamente compilado y almacenado en un fichero temporal,
   ejecutado y posteriormente borrado.

Estructura de un programa Go
------------------------------------------------------------------------

Todos los programas de Go comienzan con una declaración de módulo o
paquete (*package*). En este caso, el nombre del paquete es ``main``,
que tiene un significado especial en Go: los programas Go autónomos
deben usar el paquete ``main``.

La palabra clave ``import`` permite incluir funcionalidades de paquetes
existentes. En nuestro caso, solo necesitamos algunas funcionalidades
del paquete ``fmt``, que pertenece a la biblioteca estándar de Go. Este
implementa funciones de entrada y salida formateadas, análogas a
``printf()`` y ``scanf()`` de `C`_.

El siguiente paso es la declaración de la función ``main()``.  Go
considera esta función como el punto de entrada de la aplicación. En
otras palabras, comienza la ejecución del programa con el código que se
encuentre en la función ``main()`` del paquete ``main``.

En resumen, hay **dos características** que hacen que ``hola-mundo.go``
sea un archivo fuente que puede generar un binario ejecutable: el nombre
del paquete, que debe ser ``main``, y la presencia de la función
``main()``.

Cómo instalar Go en Windows sin necesidad de ser administrador
------------------------------------------------------------------------

Hay que descargar la versión con los archivos en forma de ``.ZIP`` (No el
instalador con extensión ``.MSI``), descomprimir en una ruta de tu elección,
y luego añadir la ruta de los ejecutables al ``PATH`` y definir una
variable de entorno a nivel usuario en ``GOROOT``. Por ejemplo, si hemos
copiado los fichero es la ruta ``C:/len/go``, habría que:

- Añadir la ruta ``C:/len/go/bin`` a la variable ``PATH`` del usuario

- Definir una nueva variable de entorno de usuario, con el nombre
  ``GOROOT``, apuntado a ``C:/len/go``

Estructuras de datos en Go
------------------------------------------------------------------------

Cada tipo de datos en Go tiene un *Zero Value*, que es asignado
automáticamente cuando se crea una variable de ese tipo sin indicarle un
valor.

Go tiene los típicos tipos de datos: números enteros, números en coma
flotante, *booleanos* y cadenas de texto (También tiene soporte para
números complejos, pero no está muy desarrollado).

Los números enteros, flotantes y complejos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Go cuenta con una gran cantidad de tipos numéricos: 12 tipos distintos
(además de algunos nombres especiales) agrupados en tres categorías. Si
vienes de un lenguaje como JavaScript, que solo utiliza un único tipo
numérico, esto podría parecer una cantidad excesiva. De hecho, algunos
tipos se emplean con frecuencia, mientras que otros resultan más
esotéricos. Comenzaremos analizando los tipos enteros, para luego pasar
a los tipos de punto flotante y al, cuanto menos inusual, tipo complejo.

Go ofrece enteros tanto con signo como sin signo en diversos tamaños,
que van desde uno hasta cuatro bytes. Son los siguientes:

================== ===================================================
Nombre             Rango de valores
================== ===================================================
``int8``           -128 a 127
``int16``          -32768 a 32767
``int32``          -2147483648 a 2147483647
``int64``          -9223372036854775808 a 9223372036854775807
``uint8``          0 a 255
``uint16``         0 a 65536
``uint32``         0 a 4294967295
``uint64``         0 a 18446744073709551615

Obviamente, el *Zero Value* para todos los tipos enteros es :math:`0`.

Go cuenta con algunos nombres especiales para los tipos enteros.
``byte`` es un alias de ``uint8``; es válido realizar asignaciones,
comparaciones u operaciones matemáticas entre un ``byte`` y un
``uint8``. Sin embargo, es poco frecuente encontrar ``uint8`` en el
código de Go; lo habitual es utilizar ``byte``.

El segundo nombre especial es ``int``, pero este tiene truco. En una CPU
de 32 bits, ``int`` es un entero con signo de 32 bits, equivalente a
``int32``. En **la mayoría** de las CPU de 64 bits, ``int`` es un entero
con signo de 64 bits, equivalente a ``int64``. Dado que ``int`` no es
consistente entre distintas plataformas, intentar realizar asignaciones,
comparaciones u operaciones matemáticas entre un ``int`` y un ``int32``
o ``int64`` sin una conversión de tipo provocará un error en tiempo de
compilación. Por defecto, los literales enteros son de tipo ``int``.

El tercer nombre especial es ``uint``. Sigue las mismas reglas que
``int``, pero para enteros sin signo.

Los números enteros se expresan por defecto en decimal. Podemos usar
distintos prefijos para cambiar la base del número. Así, usaremos ``0x``
para valores hexadecimales, ``0o`` para valores octales y ``0b`` para
números binarios.

.. warning:: Un prefijo de `0`, sin letra, es otra forma de indicar una
   representación en octal. **No** se recomiendo usarlo, es muy confuso.

Caracteres (*Runas*)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Los literales de tipo *runa* representan caracteres y van encerrados
entre comillas simples. A diferencia de otros lenguajes, las comillas
simples y las comillas dobles no son intercambiables. Los literales tipo
Runa pueden escribirse como caracteres Unicode individuales (``'a'``),
números octales de 8 bits (``'\141'``), números hexadecimales de 8
bits (``'\x61'``), números hexadecimales de 16 bits (``'\u0061'``) o
números Unicode de 32 bits (``'\U00000061'``). También existen varios
literales que utilizan secuencias de escape con barra invertida; entre
los más útiles se encuentran el salto de línea (``'\n'``), el tabulador
(``'\t'``), la comilla simple (``'\''``), la comilla doble (``'\"'``) y
la barra invertida (``'\\'``).

Cadenas de texto
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Existen dos formas distintas de indicar literales de cadena. Por lo
general, se deben utilizar comillas dobles para crear un literal de
cadena interpretado ("Greetings and Salutations"). Estos contienen cero
o más caracteres, en cualquiera de las formas permitidas.

Los únicos caracteres que no pueden aparecer son las barras invertidas,
los saltos de línea y las comillas dobles que no estén precedidos por un
carácter de escape; por ejemplo, si utilizas un literal de cadena
interpretado y deseas que "Greetings" y "Salutations" aparezcan en
líneas diferentes, y además quieres que "Salutations" aparezca entre
comillas, debes escribir: ``"Greetings and\n\"Salutations\""``.

La otra forma es con las comillas simples invertidas. Con ellas podemos
incorporar saltos de línea, barras invertidas, comillas dobles o simples:

.. code:: go

    `Greetings and
    "Salutations"`


Booleanos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El tipo ``bool`` se usa para representar valores lógicos booleanos. Las
variables de este tipo solo pueden tener dos valores ``true`` o
``false``. El valor zero de un booleano es ``false``.

Funciones incluidas de serie
------------------------------------------------------------------------

- ``len``: Devuelve la longitud de un *array*, cadena de texto, *slice*
  o mapa. Si se le pasas ``nil``, devuelve 0.

.. note:: Funciones como ``len`` viene como funciones de serie porque
   pueden hacer cosas que las funciones en Go, no; en este caso, por
   ejemplo, admite diferentes tipos de valores como parámetros de
   entrada.


Asiganción de variables
------------------------------------------------------------------------

Hay muchas formas de asignar un valor a una variable en Go, cada na de
ellas está pensada para aportar información acerca del uso de la
variable.

La forma más explicita usa la palabra reservada ``var``, seguida del
nombre, un tipo explicito, y una asignación a un valor:

.. code:: golang

   var x int = 12

Por supuesto, si el literal usado a la derecha del signo igual no se
corresponde con el tipo declarado, se produce un error de compilación.

Si omitimos el tipo, Go intentará inferirlo a partir del calor
suministado. En el siguiente código, x acaba siendo de tipo ``int``, que
es el tipo por defecto para números enteros:

.. code:: golang

   var x = 12

Podemos mantener el tipo y no asignar ninguna valor. En estos casos, se
usa el *Zero VAlue* del tipo:

.. code:: golang

   var x int

En este caso, ``x`` es un ``int``, con valor :math:`0``, que es el *Zero
Value* para ese tipo.

Por ultimo, podemos usar la expresión más sucinta, que implica el uso
del operador ``:=``. Con este operador, se declara e inicializa la
variable y se asigna automáticamente el tipo que le corresponda según
el valor:

.. code:: golang

   x := 12

En este casos, el código es equivalente a:

.. code:: golang

   var x int = 12

Esas variables luego pueden cambiar de valor, por supuesto.

.. code:: golang

    x := 0
    x = 4
    x++

Por otro lado, en Go es posible trabajar de golpe con varias variables
de forma grupal, fabricando lo que se conoce como una tupla. Las tuplas
son expresiones multivalor, donde tenemos múltiples expresiones
separadas por comas. Por ejemplo, lo siguiente es una tupla de tres
números:

3, 4, 5

La especialidad de las tuplas es que nos permite hacer lo que se conoce
como una asignación de tupla, donde mediante el operador ``:=`` podemos
declarar y asignar varias variables de forma simultánea si ponemos
varios identificadores de forma simultánea dándole varios valores, si
los ponemos todos separados por comas a la derecha del operador. Por
ejemplo, en el siguiente caso estaremos declarando tres variables ``a``,
``b`` y ``c``, dándole respectivos valores :math:`1`, :math:`2` y
:math:`4`:

.. code:: golang

    a, b, c := 1, 2, 4

Cuando se hace una asignación de tuplas, el identificador en la posición
:math:`i` en la lista de la izquierda es declarado y se le asigna el valor
inicial de la expresión :math`i` de la derecha. Es decir, que la primera
variable recibe la primera expresión; la segunda variable recibe la
segunda expresión, etc. El código equivalente sería:

.. code:: golang

    a := 1
    b := 2
    c := 4

No es necesario que los tipos de datos de cada una de las expresiones de
una tupla sean iguales; se pueden declarar varias variables con
diferentes tipos:

.. code:: golang
    
   title, year := "El violinista en el tejado", 1971


Arrays
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para cada tipo ``T`` y cada constante entera no negativa ``n``, existe
un tipo de arreglo denotado como ``[n]T``; por tanto, los arreglos de
distintas longitudes son de tipos diferentes. Los arreglos dinámicos
están disponibles como *slices* (segmentos), denotados como ``[]T`` para
un tipo ``T`` dado (a diferencia de otros lenguajes como C/C++ y Java,
donde los arreglos se denotan como ``T[]``). Estos poseen una longitud y
una capacidad que determinan cuándo es necesario asignar nueva memoria
para expandir el arreglo. Varios *slices* pueden compartir la memoria
subyacente.

Punteros
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Existen punteros para todos los tipos, y el tipo **puntero a T** se
denota como ``*T`` (similar a Rust; a diferencia de otros lenguajes como
C/C++ y C#, donde los punteros se denotan como ``T*``). La obtención de
direcciones y la indirección se realizan mediante los operadores ``&`` y
``*``, al igual que en C, o bien ocurren de forma implícita a través de
la sintaxis de llamada a métodos o acceso a atributos. **No** existe
aritmética de punteros,[e] salvo a través del tipo especial
``unsafe.Pointer`` disponible en la biblioteca estándar.

Para un par de tipos ``K`` y ``V``, el tipo ``map[K]V`` representa una
correspondencia entre claves de tipo ``K`` y valores de tipo ``V``;
puede considerarse equivalente a `Map<K, V>` en otros lenguajes. La
especificación del lenguaje de programación Go no ofrece garantías de
rendimiento ni requisitos de implementación para los tipos ``map``,
aunque, por lo general, se implementan como tablas *hash* (equivalentes a
`HashMap<K, V>` en otros lenguajes). Las tablas *hash* están integradas en
el lenguaje, contando con una sintaxis específica y funciones
predefinidas.

Canales
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

``chan T`` es un canal que permite enviar valores de tipo ``T``
entre procesos concurrentes en Go.


Cómo implementar una pila o una cola en Go
------------------------------------------------------------------------

En go, no hay implementaciones directas de ninguna de loas dos
estructuras, pero se pueden implementar facilmente con los *slices*.

Implementación de un apila o *stack* en GoLang
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Un *stack* o pila es una estrucura de datos que sigue el principio
:term:`FIFO` (*Last In, First Our*). Supongamos que queremos implementar
las operaciones ``Push``, ``Pop``, ``Peek`` e ``IsEmpty``. Una posible
implementación:

.. code: golang

    package main

    import "fmt"
    import "errors"

    // Stack struct using slice
    type Stack struct {
        elements []int
    }

    // Push adds an element to the stack
    func (s *Stack) Push(value int) {
        s.elements = append(s.elements, value)
    }

    // Pop removes and returns the top element from the stack
    func (s *Stack) Pop() (int, error) {
        if len(s.elements) == 0 {
            fmt.Println("Stack is empty!")
            return nil, error.Error("stack is empty, unable to pop")
            }
        // Get the last element
        topElement := s.elements[len(s.elements)-1]
        // Remove the last element
        s.elements = s.elements[:len(s.elements)-1]
        return topElement, nil
    }

    // Peek returns the top element without removing it
    func (s *Stack) Peek() (int, error) {
        if len(s.elements) == 0 {
            fmt.Println("Stack is empty!")
            return nil, error.Error("stack is empty, unable to peek")
        }
        return s.elements[len(s.elements)-1], nil
        }

    // IsEmpty checks if the stack is empty
    func (s *Stack) IsEmpty() bool {
        return len(s.elements) == 0
    }
    
Implementación de una cola o *queue* en GoLang
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Una cola o *queue* es una estructura de datos que sigue el principio
:term:`FIFO` (*First In, First Our*). Supongamos que queremos implementar
las operaciones ``Enqueue``, ``Dequeue``, ``Peek`` e ``IsEmpty``. Una posible
implementación:

.. code: golang

    package main
    
    import "fmt"
    import "errors"

    type Queue struct { // Queue struct using slice
        elements []int
    }
    
    func (q *Queue) Enqueue(value int) { // Adds element to the queue
        q.elements = append(q.elements, value)
    }
    
    // Dequeue removes and returns the front element from the queue
    func (q *Queue) Dequeue() (int, error) {
        if len(q.elements) == 0 {
            fmt.Println("Queue is empty!")
            return 0, errors.New("queue is empty, unable to dequeue")
            }
        frontElement := q.elements[0] // Get the first element
        q.elements = q.elements[1:] // Remove the first element
        return frontElement, nil
    }
    
    // Peek returns the front element without removing it
    func (q *Queue) Peek() (int, error) {
        if len(q.elements) == 0 {
            fmt.Println("Queue is empty!")
            return 0, errors.New("queue is empty, unable to peek")
        }
        return q.elements[0], nil
    }
    
    // IsEmpty checks if the queue is empty
    func (q *Queue) IsEmpty() bool {
        return len(q.elements) == 0
    }




.. _Cobra: https://cobra.dev/
.. _Viper: https://pkg.go.dev/github.com/spf13/viper
.. _Robert Griesemer: https://en.wikipedia.org/wiki/Robert_Griesemer
.. _Rob Pike: https://en.wikipedia.org/wiki/Rob_Pike
.. _Ken Thompson: https://en.wikipedia.org/wiki/Ken_Thompson
.. _C: https://en.wikipedia.org/wiki/C_(programming_language)
.. _Modula-2: https://en.wikipedia.org/wiki/Modula-2
.. _go.dev: https://go.dev/
