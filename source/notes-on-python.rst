Python
========================================================================

.. tags:: python, linux, development

.. contents:: Relación de contenidos
    :depth: 3

Definir la versión por defecto a usar en Linux (Con apt)
------------------------------------------------------------------------

En los sistemas Linux basados en Debian, como Ubuntu, Mint, etc. se
puede usar el programa ``update-alternatives`` para crear, borrar,
editar y mostrar información sobre determinados enlaces simbólicos que
definen valores alternativos de la distribución, como por ejemplo las
versiones de Python o de Java a utilizar por defecto.

La siguiente orden configura la versión 3.10 de Python (Debe estar
instalada previamente) como primera alternativa a usar si ejecutamos el
comando ``python``.

.. code:: shell

    sudo update-alternatives --install /usr/bin/python python /usr/bin/python3.10 1

Las opciones después de ``--install`` son:

- En enlace que queremos obtener al final

- En nombre de la alternativa que estamos ajustando

- El binario al que queremos enlazar

- El número de prioridad

Se pueden ver los valores asignados a ``python`` con el siguiente
comando:

.. code:: shell

    sudo update-alternatives --config python

Fuentes:

- `Switch Java Version with update-alternatives <https://djangocas.dev/blog/linux/switch-java-version-with-update-alternatives/>`_

- `linux - How to update-alternatives to Python 3 without breaking aptStack <https://stackoverflow.com/questions/43062608/how-to-update-alternatives-to-python-3-without-breaking-apt>`_


Cómo obtener el directorio *home* del usuario actual
------------------------------------------------------------------------

Se puede usar ``os.path.expanduser``, que funciona en todas las
plataformas (``os.environ['HOME']`` solo funciona en Unix/Linux):

.. code:: python

    from os.path import expanduser
    home = expanduser("~")

A partir de Python 3.5 también se puede usar ``pathlib.Path.home()``:

.. code:: python

    from pathlib import Path
    home = str(Path.home())

-  Fuente: `Stack Overflow: What is a Cross platform way to get the home directory <https://stackoverflow.com/questions/4028904/what-is-a-cross-platform-way-to-get-the-home-directory>`_


Anotación de tipos (*type checking*, *type hints*) con Python
------------------------------------------------------------------------

Aunque Python siempre será un lenguaje de tipado dinámico, el `PEP
484 <https://www.python.org/dev/peps/pep-0484/>`__ introduce el concepto
de **anotación de tipos** (*type hints*), que introduce la posibilidad
de añadir tipado estático opcional.

El ser opcional, las anotaciones de tipo no provocan, por si mismos,
ningún cambio en la interpretación del código. Específicamente, el
interprete no hace nada para forzar el cumplimiento o la comprobación de
estas anotaciones. De ahí el uso de la palabra *hints* (Pistas o
sugerencias en inglés). La responsabilidad de forzar o comprobar los
tipos recae en herramientas de terceras partes, como mypy.

Para añadir anotaciones de tipos a una función, solo hay que explicitar
los tipos de los parámetros, así como el valor de retorno,

Por ejemplo:

.. code:: python3

    def headline(text: str, align: bool = True) -> str:
    ...

La sintaxis ``text: str`` define que el argumento ``text`` debería ser
una cadena de texto, o sea, una instancia de ``str``. De igual manera,
el parámetro opcional ``align`` debería ser de tipo booleano, con el
valor ``True`` por defecto. Por último, la notación ``->`` indica que la
función ``headline`` debe devolver una cadena de texto.

En lo que respecta a los estilos, PEP8 sugiere las siguientes reglas:

-  Usar las reglas habituales para los dos puntos, es decir, sin
espacios antes y un espacio después: ``text: str``

-  Usar espacios antes y después del símbolo ``=`` cuando asignemos un
valor por defecto: ``align: bool = True``

-  Usar espacios antes y después de la flecha ``->``:
``def headline(...) -> str``

Estas anotaciones **no tienen ningún efecto en la ejecución**. Para
detectar posibles errores con estas anotaciones necesitamos herramientas
de terceros. La herramienta más usada para esto en
`Mypy <http://mypy-lang.org/>`__.

With composite types, you are allowed to do:

.. code:: python

    names: list
    version: tuple
    options: dict

Instead, you should use the special types defined in the ``typing``
module. These types add syntax for specifying the types of elements of
composite types. You can write the following:

.. code:: python

    from typing import Dict, List, Tuple

    names: List[str]  # ["Guido", "Jukka", "Ivan"]
    version: Tuple[int, int, int]  # (3, 7, 1)
    options: Dict[str, bool]  # {"centered": False, "capitalize": True}

Each of these types **start with a capital letter** and that they all
use square brackets to define item types.

In many cases your functions will expect **some kind of sequence**, and
not really care whether it is a list or a tuple. In these cases you
should use ``typing.Sequence``.

Note annotations are regular Python expressions. That means that you can
**define your own type aliases** by assigning them to new variables. You
can for instance create ``Card`` and ``Deck`` type aliases:

.. code:: python

    from typing import List, Tuple

    Card = Tuple[str, str]
    Deck = List[Card]

these aliases can be inspected to see what they represent:

.. code:: python

    >>> from typing import List, Tuple
    >>> Card = Tuple[str, str]
    >>> Deck = List[Card]

    >>> Deck
    typing.List[typing.Tuple[str, str]]

You may know that functions without an explicit return still return
None: While such functions technically return something, that return
value is not useful. You can add type hints saying as much by using
``None`` also as the return type:

.. code:: python

    def play(player_name: str) -> None:
        print(f"{player_name} plays")

    ret_val = play("Filip")

The annotations help catch the kinds of subtle bugs where you are trying
to use a meaningless return value. Mypy will give you a helpful warning:

.. code:: shell

    $ mypy play.py
    play.py:6: error: "play" does not return a value


Cómo desactivar los *assert* en Python?
------------------------------------------------------------------------

Hay varias formas, según queramos afectar a un proceso, un entorno o una
sección de código:

Para un proceso
~~~~~~~~~~~~~~~

Usando el flag ``-O`` desactivamos todos los *assert* del proceso.
También se puede usar ``-OO``, que además de los *assert* descarta los
*docstrings*.

En un entorno
~~~~~~~~~~~~~

Definiendo la variable de entorno ``PYTHONOPTIMIZE`` con los valores del
*flag* anterior, aplicaremos este efecto a cualquier proceso que se
arrancue en este entorno.

En una sección del código
~~~~~~~~~~~~~~~~~~~~~~~~~

La forma más sencilla sería usar un simple if para evitar la ejecución
del *assert*:

.. code:: python

    if False:
        assert False, "we know this fails, but we don't get here"

O atrapar la excepción:

.. code:: python

    try:
        assert False, "this code runs, fails, and the exception is caught"
    except AssertionError as e:
        print(repr(e))

-  Fuentes: `Stack OVerflow: Debugging - Disable assertions in Python <https://stackoverflow.com/questions/1273211/disable-assertions-in-python>`_

Librerías de terceros interesantes
------------------------------------------------------------------------

- `Pampy: The Pattern Matching for Python you always dreamed of <https://github.com/santinic/pampy>`_

- `Record terminal sessions as SVG animations <https://github.com/nbedos/termtosvg>`_

- `Molten: A minimal, extensible, fast and productive framework for building HTTP APIs with Python 3.6 and later. <https://github.com/Bogdanp/molten>`_

- `A tour in the wonderland of math with python. <https://github.com/neozhaoliang/pywonderland>`_

- `A command-line and interactive shell framework <https://github.com/facebookincubator/python-nubia>`_

- `A powerful set of Python debugging tools, based on PySnooper <https://github.com/alexmojaki/snoop>`_

- `Animation engine for explanatory math videos <https://github.com/3b1b/manim>`_

- `Voluptuous, despite the name, is a Python data validation library. <https://github.com/alecthomas/voluptuous>`_

- `Python 3.7 to JavaScript compiler - Lean, fast, open! <https://github.com/qquick/Transcrypt>`_

- `Build GUI for your Python program with JavaScript, HTML, and CSS <https://github.com/r0x0r/pywebview>`_

- `A 3d rendering library written completely in python <https://github.com/ryu577/pyray>`_

- `Download SoundCloud music at 128kbps with album art and tags <https://github.com/sdushantha/soundcloud-dl>`_

- `Content aware image resizing <https://github.com/avidLearnerInProgress/pyCAIR>`_

- `A Python utility belt containing simple tools, a stdlib like feel, and extra batteries. Hashing, Caching, Timing, Progress, and more made easy! <https://github.com/Erotemic/ubelt>`_

- `Terminal session recorder <https://github.com/asciinema/asciinema>`_

- `Fast, asynchronous and elegant Python web framework <https://github.com/vibora-io/vibora>`_


Sobre el funcionamiento interno de Python
------------------------------------------------------------------------

CPython internals: A ten-hour codewalk through the Python interpreter source code
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

-  http://www.pgbovine.net/cpython-internals.htm

Allison Kaptur - Bytes in the Machine: Inside the CPython interpreter - PyCon 2015
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

-  https://www.youtube.com/watch?v=HVUTjQzESeo

Cómo implementar el patrón ``Singleton``, en Python
------------------------------------------------------------------------

Método 1: Usando un decorador
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: python

    def singleton(class_):
        instances = {}
        def getinstance(*args, **kwargs):
            if class_ not in instances:
                instances[class_] = class_(*args, **kwargs)
            return instances[class_]
        return getinstance

    @singleton
    class MyClass(BaseClass):
        pass

Ventajas: Los decoradores son más intuitivos que las herencias múltiples
o las metaclases.

Contras: Aunque los objetos creados con ``MyClass`` son auténticos
objetos *Singleton*, ``MyClass`` es sí es solo una función, no una
clase, así que no se pueden usar métodos de clase, por ejemplo.

Además, si tenemos:

.. code:: python

    x = MyClass();
    y = MyClass();
    t = type(x)();

Entonces ``x == y`` pero ``x != t`` e ``y != t``.

Método 2: Usando una clase base
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: python

    class Singleton(object):

        _instance = None

        def __new__(class_, *args, **kwargs):
            if not isinstance(class_._instance, class_):
                class_._instance = object.__new__(class_, *args, **kwargs)
            return class_._instance

    class MyClass(Singleton, BaseClass):
        pass

**Ventajas**

- Es una clase de verdad.

**Contras**

- Herencia múltiple: La llamada a ``__new__`` podría ser reescrita
mediante herencia en una clase derivada.

- Más complicado de lo necesario

Método 3: Usando una metaclase:
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: python

    class Singleton(type):

        _instances = {}

        def __call__(cls, *args, **kwargs):
            if cls not in cls._instances:
                cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
            return cls._instances[cls]

En Python 2:

.. code:: python

    class MyClass(BaseClass):
        __metaclass__ = Singleton
        ...

En Python 3:

.. code:: python

    class MyClass(BaseClass, metaclass=Singleton):
        ...

O para que funcione en ambas versiones, con ``six``:

.. code:: python

    import six

    @six.add_metaclass(Singleton)
    class MyClass(BaseClass):
        ...

Ventajas:

- Es una autentica clase.

- Funciona perfectamente con herencias múltiples.

- Usa las metaclases para lo que realmente debe utilizarse

Método 4: Con un módulo
~~~~~~~~~~~~~~~~~~~~~~~

Un simple módulo ``singleton.py``

Ventajas:

- Lo simple es mejor que lo complejo
- Parece la forma más *Pythonica*

Contras:

- No es ``lazy`` (Aunque no es difícil de implementar)

Fuente: `Creating a singleton in Python - Stack Overflow <https://stackoverflow.com/questions/6760685/creating-a-singleton-in-python>`_


Como dividir una secuencia en lotes de tamaño máximo (*batch*)
------------------------------------------------------------------------

Hay una forma muy elegante descrita por el usuario
`sanderle <https://stackoverflow.com/users/577088/senderle>`_
en `Stack Overflow <https://stackoverflow.com/questions/312443/how-do-you-split-a-list-into-evenly-sized-chunks/22045226#22045226>`_:

.. code:: python

    from itertools import islice

    def batch(it, size):
        it = iter(it)
        return iter(lambda: tuple(islice(it, size)), tuple())

El truco usa una propiedad relativamente desconocida de la función
``iter``: Puede ser llamada con uno o dos parámetros. Si se especifican
dos parámetros, el segundo es un `centinela
<https://en.wikipedia.org/wiki/Sentinel_value>`__, por lo que será
devuelto cuando la secuencia haya terminado. Según la documentación:

    ``iter(o, [sentinel])``: Return an iterator object. The first
    argument is interpreted very differently depending on the presence of
    the second argument. Without a second argument, ``o`` must be a
    collection object which supports the iteration protocol (the
    ``__iter__()`` method), or it must support the sequence protocol (the
    ``__getitem__()`` method with integer arguments starting at 0). If it
    does not support either of those protocols, ``TypeError`` is raised.
    If the second argument, ``sentinel``, is given, then ``o`` must be a
    callable object. The iterator created in this case will call ``o``
    with no arguments for each call to its ``next()`` method; if the
    value returned is equal to ``sentinel``, ``StopIteration`` will be
    raised, otherwise the value will be returned.

Libs and news
------------------------------------------------------------------------

pygame 1.9.5 released
~~~~~~~~~~~~~~~~~~~~~

https://www.pygame.org/news/2019/3/1-9-5-released-into-the-wilds

Every single source file has been heavily modified and moved in this
release. Initial (source code only) support for SDL2 has been merged
in. We also support compiling with SDL1 in the same code base, so the
migration to pygame 2 is easier. pygame 2 will be released with SDL2
being the default backend when some remaining issues are ironed out.
The 1.9.x releases will continue with SDL1 until then. Also, the C
API of pygame is undergoing a transformation with lots of cleanups.
Then there have been plenty of other cleanups all throughout the
python code as well. There’s still lots to clean up, but things
should be significantly easier for people to contribute (👋 hello and
thanks new contributors!). The documentation has been improved with
better examples links, search functionality, and improved navigation.
Support for older Macs, and newer Macs has been improved. The mask,
midi, draw, and math modules have gotten lots of polish with rough
edges removed.

OpenCV-Python Cheat Sheet
------------------------------------------------------------------------

From Importing Images to Face Detection, Cropping, Resizing, Rotating,
Thresholding, Blurring, Drawing & Writing on an image, Face Detection &
Contouring to detect objects. All Explained.

https://heartbeat.fritz.ai/opencv-python-cheat-sheet-from-importing-images-to-face-detection-52919da36433

OpenCV is an open source computer vision and machine learning
library. It has 2500+ optimized algorithms—a comprehensive set of
both classic and state-of-the-art computer vision and machine
learning algorithms. It has many interfaces, including Python, Java,
C++, and Matlab.

Here, we’re gonna tackle the Python interface.

Table of Contents

- Installation
- Importing/Viewing an Image
- Cropping
- Resizing
- Rotating
- Grayscaling and Thresholding
- Blurring/Smoothing
- Drawing a Rectangle/Bounding Box
- Drawing a Line
- Writing on an Image
- Face Detection
- Contours—A Method for Object Detection
- Saving an Image

Working with PDFs in Python: Reading and Splitting
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

https://stackabuse.com/working-with-pdfs-in-python-reading-and-splitting/

This article is the beginning of a little series, and will cover
these helpful Python libraries. In Part One we will focus on the
manipulation of existing PDFs. You will learn how to read and extract
the content (both text and images), rotate single pages, and split
documents into its individual pages. Part Two will cover adding a
watermark based on overlays. Part Three will exclusively focus on
writing/creating PDFs, and will also include both deleting and
re-combining single pages into a new document.

Creating a GUI Application for NASA’s API with wxPython
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

https://www.blog.pythonlibrary.org/2019/04/18/creating-a-gui-application-for-nasas-api-with-wxpython/

Growing up, I have always found the universe and space in general to
be exciting. It is fun to dream about what worlds remain unexplored.
I also enjoy seeing photos from other worlds or thinking about the
vastness of space. What does this have to do with Python though?
Well, the National Aeronautics and Space Administration (NASA) has a
web API that allows you to search their image library.

PySnooper - Never use print for debugging again
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

https://github.com/cool-RR/PySnooper

PySnooper is a poor man’s debugger. You’re trying to figure out why
your Python code isn’t doing what you think it should be doing. You’d
love to use a full-fledged debugger with breakpoints and watches, but
you can’t be bothered to set one up right now.

You want to know which lines are running and which aren’t, and what the
values of the local variables are.

Most people would use print lines, in strategic locations, some of them
showing the values of variables.

PySnooper lets you do the same, except instead of carefully crafting the
right print lines, you just add one decorator line to the function
you’re interested in. You’ll get a play-by-play log of your function,
including which lines ran and when, and exactly when local variables
were changed.

Distributed notifications using websockets
------------------------------------------

Dino is a distributed notification service intended to push events to
groups of clients. Example use cases are chat server, real-time
notifications for websites, push notifications for mobile apps,
multi-player browser games, and more. Dino is un-opinionated and any
kind of events can be sent, meaning Dino only acts as the router of
events between clients.

Any number of nodes can be started on different machines or same machine
on different port. Flask will handle connection routing using either
Redis or RabbitMQ as a message queue internally. An nginx reverse proxy
needs to sit in-front of all these nodes with sticky sessions (ip_hash).
Fail-over can be configured in nginx for high availability.

Fuentes:

- `GitHub - thenetcircle/dino: Distributed notifications using websockets <https://github.com/thenetcircle/dino/>`_

Teaching a kid to code with Pygame Zero
------------------------------------------------------------------------

How can you excite a kid about coding and computers? As a software
developer and father of two children, I think about this question
often. A person with software skills can have big advantages in our
modern world, so I’d like to equip my kids for their future.

In my home, we play video games together. My children (aged six and
four) watch me play through many classics like Super Mario World and The
Legend of Zelda: A Link to the Past. They like spending that time with
daddy and are really engaged with the video game. When I considered how
my six year old son might enjoy coding, using video games as the channel
into computing was a very natural idea.

Fuentes:

- `Teaching a kid to code with Pygame Zero - Matt
Layman <https://www.mattlayman.com/blog/2019/teach-kid-code-pygame-zero/>`_

Getting to Know Python 3.7: Data Classes, async/await and More!
------------------------------------------------------------------------

https://blog.heroku.com/python37-dataclasses-async-await

If you’re like me, or like many other Python developers, you’ve
probably lived (and maybe migrated) through a few version releases.
Python 3.7(.3), one of the latest releases, includes some impressive
new language features that help to keep Python one of the easiest,
and most powerful languages out there. If you’re already using a
Python 3.x version, you should consider upgrading to Python 3.7. Read
on to learn more about some of the exciting features and
improvements.

Reproducing Images using a Genetic Algorithm with Python
------------------------------------------------------------------------

https://heartbeat.fritz.ai/reproducing-images-using-a-genetic-algorithm-with-python-91fc701ff84

This tutorial uses a genetic algorithm to reproduce images, starting
with randomly generated ones and evolving the pixel values.

Regarding the implementation of GA in Python, I also prepared a tutorial
titled “Genetic Algorithm Implementation in Python” which discusses how
to implement GA in details. It is available at these links:

https://www.linkedin.com/pulse/genetic-algorithm-implementation-python-ahmed-gad

Python at Netflix
------------------------------------------------------------------------

https://medium.com/netflix-techblog/python-at-netflix-bba45dae649e

As many of us prepare to go to PyCon, we wanted to share a sampling
of how Python is used at Netflix. We use Python through the full
content lifecycle, from deciding which content to fund all the way to
operating the CDN that serves the final video to 148 million members.
We use and contribute to many open-source Python packages, some of
which are mentioned below. If any of this interests you, check out
the jobs site or find us at PyCon. We have donated a few Netflix
Originals posters to the PyLadies Auction and look forward to seeing
you all there.

Python 3 at Mozilla
------------------------------------------------------------------------

https://ahal.ca/blog/2019/python-3-at-mozilla/

Mozilla uses a lot of Python. Most of our build system, CI
configuration, test harnesses, command line tooling and countless
other scripts, tools or Github projects are all handled by Python. In
mozilla-central there are over 3500 Python files (excluding third
party files), comprising roughly 230k lines of code. Additionally
there are 462 repositories labelled with Python in the Mozilla org on
Github (though many of these are not active). That’s a lot of Python,
and most of it is Python 2.

With Python 2’s exaugural year well underway, it is a good time to take
stock of the situation and ask some questions. How far along has Mozilla
come in the Python 3 migration? Which large work items lie on the
critical path? And do we have a plan to get to a good state in time for
Python 2’s EOL on January 1st, 2020?

Python INTRO
------------------------------------------------------------------------

Some of the most popular online interpreters and codepads. Give them a
go to find your favorite.

- https://www.python.org/shell/

- https://www.onlinegdb.com/online_python_interpreter

- https://repl.it/languages/python3

- https://www.tutorialspoint.com/execute_python3_online.php

- https://rextester.com/l/python3_online_compiler

- `Your Python Trinket <https://trinket.io/python3>`__

Palabras reservadas en Python (*keywords*)
------------------------------------------------------------------------

========== ============ =========== ============ ==========
keyword    keyword      keyword     keyword      keyword
========== ============ =========== ============ ==========
``False``  ``class``    ``finally`` ``is``       ``return``
``None``   ``continue`` ``for``     ``lambda``   ``try``
``True``   ``def``      ``from``    ``nonlocal`` ``while``
``and``    ``del``      ``global``  ``not``      ``with``
``as``     ``elif``     ``if``      ``or``       ``yield``
``assert`` ``else``     ``import``  ``pass``
``break``  ``except``   ``in``      ``raise``
========== ============ =========== ============ ==========

Cómo definir un objeto/clase para que sea iterable, en PY2 y PY3
------------------------------------------------------------------------

Hay que definir en la clase los métodos ``__iter__`` y ``__next__``.
Para que sea compatible con Python 2.x, hay que definir también un
método ``next`` que sea un alias a ``__next__``:

.. code:: python

    class Trio:

        def __init__(self, a=1, b=2, c=3):
            self.a = a
            self.b = b
            self.c = c

        def __iter__(self):
            self._index = -1
            return self

        def __next__(self):
            self._index += 1
            if self._index == 0:
                return self.a
            elif self._index == 1:
                return self.b
            elif self._index == 2:
                return self.c
            raise StopIteration

            next = __next__  # For Python 2.x

        trio = Trio()
        assert list(trio) == [1, 2, 3]

El método ``__next__`` tiene que elevar la excepción ``StopIteration``
cuando llegue al final de la secuencia.

Fuente:

-  `python - How to make an object both a Python2 and Python3 iterator <https://stackoverflow.com/questions/29578469/how-to-make-an-object-both-a-python2-and-python3-iterator>`_


Cómo acceder a información sobre el llamador de una función.
------------------------------------------------------------------------

Podemos usar el módulo de la librería estándar
```inspect`` <https://docs.python.org/3/library/inspect.html>`__.
Llamando a ``inspect.currentframe()`` obtenemos el ``frame`` de
ejecución actual.

Los *frames* de ejecución forman una pila o *stack*. En cada *frame*,
excepto el primero, hay una referencia al *frame* anterior (es decir,
desde el que ha sido llamado). Esta referencia está en el atributo
``f_back``. Si el *frame* fuera el primero, entonces ``f_back`` será
``None``. Veámoslo con el siguiente ejemplo:

.. code:: python

    import inspect

    print('Frame actual:', inspect.currentframe())
    print('Frame anterior:', inspect.currentframe().f_back)

Si ejecutamos el código anterior directamente desde el interprete o
escribiendo un fichero y ejecutándolo directamente (Es decir, no
importándolo), la salida sería algo como:

.. code::

    Frame actual: <frame at 0x7f757640fc40, file '<stdin>', line 1, code <module>>
    Frame anterior: None

Sabiendo como obtener, si existiese, el *frame* anterior, podemos usar
la función ``inspect.getmodule`` para obtener el módulo en que esta
definida el código que está siendo ejecutando en el *frame*. Supongamos
que tenemos estos dos ficheros, ``foo.py`` y ``bar.py``:

El código de ``foo.py`` sería:

.. code:: python

    import bar

    bar.f()

Y el de bar:

.. code:: python

    import inspect

    def f():
        current_frame = inspect.currentframe()
        if current_frame.f_back:
            _mod = inspect.getmodule(current_frame.f_back)
            print('La función f ha sido llamada desde {_mod.__name__}')

Si ahora ejecutamos ``foo.py``, obtendríamos:

.. code:: shell

    $ python foo.py
    La función f ha sido llamada desde __main__

Nota: Recordar que ``__main__`` siempre será el nombre del módulo que se
ejecute directamente desde el interprete, independientemente de como se
llame el fichero.

Si importamos ``foo.py``, el código también se ejecutará, pero esta vez
veremos el nombre correcto del módulo en la salida:

.. code:: shell

    $ python -c "import foo"
    La función f ha sido llamada desde foo

Esto puede ser de interés para funciones de traza, *logging*, etc.

Como instalar Python 3.12 en Ubuntu, Debian y Linux Mint
------------------------------------------------------------------------

Las instrucciones que siguen usan como base la subversión actual, que es
la ``3.12.4``, a fecha 3 de julio de 2024 (La ``3.12.5`` se espera para
el 6 de agosto de 2024). En `esta página se puede consultar el
calendario de versiones liberadas para la versión 3.12 de
Python <https://peps.python.org/pep-0693/>`__. Seguramente cuando leas
esto haya una versión más avanzada, lo que significa que hay que cambiar
todas las ordenes que hagan referencia a la versión ``3.12.4`` por la
actual.

Todos los cambios en las ramas ``3.12.*`` en principio son seguros de
aplicar. Con el `esquema de numeración de versiones actual de
Python <https://docs.python.org/es/3/faq/general.html#how-does-the-python-version-numbering-scheme-work>`__,
los cambios en la *microversión* (Por ejemplo de ``3.12.4`` a
``3.12.5``) son versiones de corrección de errores y no rompen código
previo, así que en principio no debería haber problema en actualizar de
*microversión*.

Los siguientes pasos deberían funcionar:

Preparar el entorno:
~~~~~~~~~~~~~~~~~~~~

.. code:: shell

sudo apt update
sudo apt upgrade
sudo apt install wget build-essential checkinstall
sudo apt install libreadline-dev libncursesw5-dev libssl-dev
sudo apt install libsqlite3-dev tk-dev libgdbm-dev libc6-dev
sudo apt install libbz2-dev libffi-dev zlib1g-dev

Obtener el código fuente de Python 3.12
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: shell

cd /tmp
wget https://www.python.org/ftp/python/3.12.4/Python-3.12.4.tar.xz
tar -xf Python-3.12.4.tar.xz
cd Python-3.12.4

Compilar e instalar la versión 3.12 (Como opcional)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: shell

./configure --enable-optimizations
make -j $(nproc)
sudo make altinstall

-  El *flag* ``--enable-optimizations`` ejecuta varios test para
intentar optimizar el compilado, por lo que puede tardar un poco más
de lo normal.

-  El parámetro ``-j $(nproc)`` agiliza el compilado indicando que use
todos los núcleos o *cores* disponibes.

-  La orden ``make altinstall`` realiza una instalación alternativa, lo
que significa que el Python del sistema seguira siendo el original.
Podemos acceder al nuevo interprete usando ``python3.12``

Podemos verificar la instalacion con:

.. code:: shell

python3.12 --version

Limpieza
~~~~~~~~

Podemos limpiar los ficheros que hemos descargado, así como todos los
*artifacts* creados por la compilación:

.. code:: shell

cd /tmp
rm -r Python-3.12.4.tar.xz Python-3.12.4

Cómo deshabilitar determinados mensajes en pylint
------------------------------------------------------------------------

Desde la versión 0.25.3, se pueden usar nombres simbólicos para
referirnos a determinados mensajes, en vez de tener que usar los códigos
numéricos. Por ejemplo:

.. code::

    # pylint: disable=locally-disabled, multiple-statements, fixme, line-too-long

Para no tener que especificarlo en cada invocación, podemos poner una
entrada en el fichero ``.pylintrc`` o ``~/.pylintrc`` con el nombre
``disable`` en una sección que se llame ``[MESSAGES CONTROL]``, por
ejemplo:

.. code::

    # .lintrc

    [MESSAGES CONTROL]
    disable=locally-disabled, multiple-statements


El concepto de ámbito o *scope* en Python. La regla LEGB
------------------------------------------------------------------------

El concepto de ámbito o *scope* determina la visibilidad de una variable
dentro del código. Concretamente, se define de que manera, y en que
orden, se buscan las variables en un determinado momento y lugar. El
*scope* varía dependiendo del lugar en que estamos y del lugar en que
está definida la variable. Las siglas LEGB son una regla nemotécnica
para recordar las reglas usadas en la determinación del ámbito.

Las letras del acrónimo significan *Local*, *Enclosing*, *Global* y
*Built-in*. De esta manera, se recuerdan tanto los diferentes *scopes*
como el orden que se sigue para realizar la búsqueda.

Cómo saber si estamos dentro de un entorno virtual o no
--------------------------------------------------------------------------

Cuando se activa un entorno virtual de Python, se suele definir la
variable de entorno ``VIRTUAL_ENV`` con la ruta donde reside el entorno.
Si la variable no está definida, podemos asumir que estamos en el
interprete del sistema.

.. code:: python
    import os

    if 'VIRTUAL_ENV' in os.environ:
        print("Inside venv")
    else:
        print("Not in venv")

Si quisiéramos comprobarlo desde un *script* de *shell*:

.. code:: shell

   if [ ! -v VIRTUAL_ENV ]; then
       echo "Activando entorno virtual"
       source .venv/bin/activate
   else
       echo "Ya activado entorno virtual: ${VIRTUAL_ENV}"
   fi
    
.. note:: El ``-v`` es verdadero si la variable esta definida y tiene un
   valor, falso en caso contrario. Lo negamos con ``!``. Lo he puesto de
   esta forma porque la mayoría de las veces lo que quiero es activar el
   entorno virtual si **no** estuviera activo.

.. warning:: No es un método universal al 100%, puede haber entornos
   virtuales complicados en los que esto no funcione. También puede dar
   problemas si hay varios entornos virtuales. Digamos que funcionará en
   la mayoría de los casos,pero conviene comprobarlo.

Fuente: https://www.geeksforgeeks.org/python/determining-if-python-is-running-in-a-virtualenv/

Cómo saber más cosas sobre el funcionamiento interno de Python
------------------------------------------------------------------------

- `Your Guide to the CPython Source Code`_ - By Anthony Shaw, in Real
  Python.

- `Yet Another Guide tour of CPython`_ - (But this one is by the BDFL. :-)


- PEG - `Parsing expression grammar`_ - Una gramática de expresiones de
  análisis es un tipo de gramática formal analítica; es decir, describe
  un lenguaje formal mediante un conjunto de reglas para reconocer
  cadenas pertenecientes a dicho lenguaje.

- `CPython's internals`_ - Una selección de referencias sobre la
  arquitectura de CPython, orientadas a que comprendas el funcionamiento
  interno de CPython y su evolución

- `CPython internals: A ten-hour codewalk through the Python Interpreter
  Code`_ - Tutorial para empezar a comprender las interioridades de
  Python, en forma de 10 horas de vídeo.


- `Internals of CPython`_ - This document is based on the work of
  Prashanth Raghu*, who wrote Internals of CPython 3.6. You can find it
  at this Google document and Python Core-Mentorship 2017-Jan. Also
  reference from Guido "Yet another guided tour of CPython", and
  cpython-devguide chapter compiler.

- `Green Tree Snakes`_ - La documentación perdida de los AST de Python.

- `The fundamental types of Python - a diagram`_ - Los tipos fundamentales
  de Python, en diagramas.

- `Coding Patterns for Python Extensions`_ - Este proyecto explora
  patrones fiables para codificar extensiones de Python en ``C``. Cubre los
  conceptos básicos de cuenta de referencias, excepciones y la creación
  de funciones que sea seguras y eficientes.


.. _Coding Patterns for Python Extensions: https://pythonextensionpatterns.readthedocs.io/en/latest/
.. _CPython internals\: A ten-hour codewalk through the Python Interpreter Code: https://www.youtube.com/playlist?list=PLzV58Zm8FuBL6OAv1Yu6AwXZrnsFbbR0S
.. _Cpython's internals: https://devguide.python.org/internals/index.html
.. _Green Tree Snakes: https://greentreesnakes.readthedocs.io/en/latest/ 
.. _Internals of CPython: https://hackmd.io/@klouielu/ByMHBMjFe
.. _Parsing expression pattern: https://en.wikipedia.org/wiki/Parsing_expression_grammar
.. _The fundamental types of Python - a diagram: https://eli.thegreenplace.net/2012/04/03/the-fundamental-types-of-python-a-diagram
.. _Yet Another Guide tour of CPython: https://www.dropbox.com/scl/fi/2br6ha5bul6im9cce4p1v/Yet-another-guided-tour-of-CPython.paper?rlkey=1jsbv4s76skx4y450eltipd9o&dl=0
.. _Your Guide to the CPython Source Code: https://realpython.com/cpython-source-code-guide/#compiling-cpython-linux
