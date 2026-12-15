Postgresql
========================================================================

.. tags:: database,python,linux


Sobre :index:`PostgreSQL`
------------------------------------------------------------------------

**PostgreSQL**, también llamado simplemente **Postgres**, es un sistema
de gestión de bases de datos relacional orientado a objetos y de código
abierto, publicado bajo la licencia PostgreSQL, similar a
la\ `BSD <https://es.wikipedia.org/wiki/Licencia_BSD>`_ o la
`MIT <https://es.wikipedia.org/wiki/Licencia_MIT>`_.

Cómo instalar Postgresql en Ubuntu
------------------------------------------------------------------------

Primero, refrescar el índice de paquetes local:

.. code:: shell

    sudo apt update

Ahora instalamos el paquete ``postgresql``, junto con
``postgresql-contrib``, que nos añade algunas utilidades y funcionalidad
adicional:

.. code:: shell

    sudo apt install postgresql postgresql-contrib

Podemos verificar que el *daemon* está arrancado con:

.. code:: shell

    sudo systemctl status postgresql.service

Si no lo estuviera, arrancarlo con:

.. code:: shell

    sudo systemctl start postgresql.service

Qué es un esquema en PostgreSQL
------------------------------------------------------------------------

PostgreSQL usa el término **esquema** (de forma confusa) para dos cosas
diferentes: la estructura general de la base de datos y los espacios de
nombres de esquema.

Un **esquema** (en el segundo sentido) es un contenedor de nivel
superior que agrupa tablas, vistas, funciones y otros objetos de base de
datos relacionados lógicamente entre sí.

PostgreSQL soporta varios esquemas dentro de una misma base de datos, lo
que ayuda a organizar la base de datos de forma lógica y facilitan la
gestión de permisos, evitando conflictos de nombres y separando las
partes de una aplicación grande.

Por defecto, todas las tablas viven en el esquema ``public``. En
aplicaciones más grandes, se pueden usar espacios de nombres para
organizar tablas, como por ejemplo: ``auth.users``,
``billing.invoices``, ``analytics.events``. Esto mantiene limpio el
espacio de nombres público y permite administrar permisos a nivel de
espacio de nombres como:

.. code:: sql

    GRANT USAGE ON SCHEMA billing TO billing_role.

Dentro de una base de datos, los nombres de los esquemas deben ser:
únicos. Además, cada base de datos debe incluir al menos un esquema.
Cada vez que se instala una nueva base de datos, se crea el esquema por
defecto ya mencionado, ``public``.

El comando más simple para crear un esquema dentro de una base de datos
es:

.. code:: sql

    CREATE SCHEMA pokemon;

Este comando requiere privilegios de creación en la base de datos, y el
esquema recién creado, ``pokemon``, será propiedad del usuario que invoca
el comando. Una invocación más compleja puede incluir elementos
opcionales que especifiquen un propietario diferente, e incluso puede
incluir sentencias DDL que instancien objetos de base de datos dentro
del esquema.

Los objetos adicionales de la base de datos se pueden crear
posteriormente de forma directa, por ejemplo, se añadiría una tabla
adicional al esquema con

.. code:: sql

    CREATE TABLE pokemon.monster (
        name text,
        generation int,
        attack int,
        defense int
        );

El prefijo del nombre de la tabla indica el nombre del esquema. Esto
es necesario porque por defecto, es decir, sin especificación explícita
del esquema, los nuevos objetos de la base de datos se crean dentro de
lo que es el esquema actual, que cubriremos a continuación.

El esquema actual
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Si no cualificamos el nombre de un objeto (tabla, vista, índice, etc.)
se entenderá que está en el esquema que esté definido como **esquema
actual**. Los objetos en el esquema actual pueden ser referenciados sin
calificar, pero referirse a objetos con nombres similares en otros
esquemas requiere calificar el nombre anteponiendo el nombre del esquema
como se vio antes.

El esquema actual se deriva del parámetro de configuración
``search_path``. Este parámetro almacena una lista separada por comas de
nombres de esquemas y puede examinarse con el comando

.. code:: sql

    SHOW search_path;

Y establecer un nuevo valor con:

.. code:: sql

    SET search_path TO schema ;

El primer nombre de esquema de la lista es el *esquema actual* y es
donde se crean los nuevos objetos si se especifican sin calificar el
nombre del esquema. La lista de nombres de esquemas separada por comas
también sirve para determinar el orden de búsqueda por el que el sistema
localiza los objetos existentes sin calificar. 

En la configuración por defecto, la consulta de la variable de
configuración ``search_path`` revela este valor:


.. code:: sql

    SHOW search_path; Search_path-------------- "$user", public

El sistema interpreta el primer valor mostrado arriba como **el nombre
del usuario actual conectado** y se amolda al caso habitual donde cada
usuario tiene asignado un esquema con el mismo nombre que su nombre del
usuario. Si no se ha creado tal esquema con nombre de usuario, esa
entrada se ignora y el esquema «público» se convierte en el esquema
actual en el que se crean los nuevos objetos.

También hay una función de información del sistema que devuelve el
esquema actual con una consulta

.. code:: sql

    select current_schema();

El propietario de un esquema puede cambiar el nombre, siempre que el
usuario también tenga privilegios de creación para la base de datos,
con:

.. code:: sql

    ALTER SCHEMA pokemon RENAME TO pokedb;

Por último, para eliminar un esquema de una base de datos, existe un
comando ``drop``:

.. code:: sql

    DROP SCHEMA pokemon;

El comando ``DROP`` fallará si el esquema contiene algún objeto, por lo
que éste debe ser eliminado primero, u opcionalmente se puede eliminar
recursivamente un esquema todo su contenido con la opción ``CASCADE``:

.. code:: sql

    DROP SCHEMA pokemon CASCADE;

Fuentes: 

- `Fundamentos de la gestión de esquemas en PostgreSQL`_
- `Guia de diseño de Esquemas PostgreSQL`_


.. _Fundamentos de la gestión de esquemas en PostgreSQL: https://lilinguas.com/es/fundamentos-de-la-gesti%C3%B3n-de-esquemas-en-postgresql/

.. _Guia de diseño de Esquemas PostgreSQL: https://erflow.io/es/blog/postgresql-schema-design-guide
  
Meta Comandos de psql
------------------------------------------------------------------------

psql: el cliente que vas a usar cada día

psql es el cliente de consola oficial. Es mucho más que un prompt SQL: tiene meta-comandos, ejecución de scripts, formatos de salida, variables, historial persistente y autocompletado.

Meta-comandos que uso constantemente:

- ``\l``               -- listar bases de datos
- ``\c nombre``        -- conectarse a una base de datos
- ``\dt``              -- listar tablas
- ``\dt+``             -- con tamaños y descripciones
- ``\d tabla``         -- describir una tabla
- ``\d+ tabla``       -- con detalles extra
- ``\di``              -- listar índices
- ``\df``              -- listar funciones
- ``\du``              -- listar roles
- ``\dn``              -- listar schemas
- ``\dx``              -- listar extensiones instaladas
- ``\timing on``       -- mostrar tiempo de ejecución
- ``\x``               -- toggle formato expandido (útil para filas anchas)
- ``\e``               -- abrir $EDITOR para escribir la consulta
- ``\i fichero.sql``   -- ejecutar script
- ``\q``               -- salir
- ``\?``               -- ayuda de meta-comandos


Entender los roles de PostgreSQL
------------------------------------------------------------------------

Postgres Usa un concepto llamado **roles** para gestionar la
autenticación y la autorización. Estos aspectos se gestiona de forma
similar a los grupos y usuarios de Linux,

Tras la instalación, Postgres está configurado inicialmente para utilizar
un esquema de autenticación llamado **``ident``** que funciona asociando
los roles de Postgres con una cuenta de usuario de Linux/Unix. Si existe
un role determinado en Postgres, entonces un usuario con el mismo login
o *username* que el rol puede validarse con este sistema.

La instalación también crea por defecto un usuario Linux/Unix llamada
``postgres``, que se asocia automáticamente, mediante el mecanismo
explicado en el párrafo anterior, con el Rol ``Postgres``.

Podemos conectar a Postgres con esta cuenta impersonándonos primero como
el usuario ``postgres``:

.. code:: shell

    sudo -i -u postgres

Y luego accedemos al cliente de Postgres con:

.. code:: shell

    psql

Otra forma de hacerlo es combinar los dos pasos anteriores en uno solo:

.. code:: shell

    sudo -u postgres psql

Cómo salir del intérprete psql (PostgreSQL)
------------------------------------------------------------------------

Para salir del interprete psql hay que usar ``\q``.


Cómo mostrar los roles/usuarios ya existentes en PostgreSQL
------------------------------------------------------------------------

El comando ``\du`` es la forma más rápida.

Otro método puede ser consultar el catalogo del sistema, que almacena en
la tabla ``pg_roles`` esa información:

.. code:: sql

    SELECT rolname FROM pg_roles;

Fuentes:

-  `How to show all users in PostgreSQL <https://www.w3resource.com/PostgreSQL/snippets/postgresql-show-users.php>`_

Cómo crear un nuevo rol en PostgreSQL
------------------------------------------------------------------------

Si estamos conectados con el usuario ``postgres``, la forma más fácil de
crear un nuevo rol es:

.. code:: shell

    createuser --interactive

Si estamos con otro usuario podemos usar ``sudo``:

.. code:: shell

    sudo -u postgres createuser --interactive

El programa nos preguntará interactivamente por las propiedades del
usuario.

Fuente:

- `How To Install PostgreSQL on Ubuntu 20.04 <https://www.digitalocean.com/community/tutorials/how-to-install-postgresql-on-ubuntu-20-04-quickstart>`_


Cómo crear una base de datos PostgreSQL
------------------------------------------------------------------------

1) Suponiendo que el servidor de PostgreSQL esté activo, nos conectamos
con un usuario con privilegios de administrador, normalmente
``postgres``:

.. code:: shell

    sudo -u postgres psql postgres

2) Creamos el usuario (Rol) con el que nos conectaremos

.. code:: sql

    CREATE ROLE epublisher WITH CREATEDB LOGIN PASSWORD 'epublisher';

3) Nos conectamos como ese usuario y creamos la base de datos con:

.. code:: sql

    CREATE DATABASE epublisher OWNER epublisher;

O creamos la base de datos y le asignamos todos los privilegios de la
misma al usuario:

.. code:: sql

    GRANT ALL PRIVILEGES ON DATABASE epublisher to epublisher;

Cómo crear un esquema (Equivalente a un tablespace en Oracle)
------------------------------------------------------------------------

Usando la sentencia ``CREATE SCHEMA``:

.. code:: sql

    CREATE SCHEMA [IF NOT EXISTS] schema_name [ AUTHORIZATION user_name ];

Por ejemplo:

.. code:: sql

    CREATE SCHEMA IF NOT EXISTS test AUTHORIZATION joe;

Crea un esquema o espacio de nombres llamado ``test``, que es propiedad
del usuario ``joe``, a menos que ya existiera un esquema con ese nombre
(Sin importar quien sea el propietario de ese esquema).

Fuente: `PostgreSQL Documentation 9.3 CREATE SCHEMA <https://www.postgresql.org/docs/9.3/sql-createschema.html>`_.

Como cambiar la contraseña de un usuario
------------------------------------------------------------------------

Con una conexión establecida con el usuarios en cuestión, ejecutar la
siguiente orden (En el ejemplo se supone que el usuario es
``postgres``):

.. code:: sql

    ALTER USER postgres PASSWORD 'myPassword';

En caso de éxito, obtendremos una salida:

::

    ALTER ROLE

Fuente: `How to Set the Default User Password in PostgreSQLy <https://chartio.com/resources/tutorials/how-to-set-the-default-user-password-in-postgresql/>`__

Cómo saber cual es la conexión activa
------------------------------------------------------------------------

Desde pgsql, podemos hacer:

.. code::

    \conninfo

O usando sql directamente:

..code:: sql

    Select current_database();


Cómo cambiar la longitud de datos de una columna sin perder datos
------------------------------------------------------------------------

.. code:: sql

    ALTER TABLE table_name ALTER COLUMN column_name TYPE CHARACTER VARCHAR(120);

-  Fuente: `HOW TO INCREASE THE LENGTH OF A CHARACTER VARYING DATATYPE IN POSTGRES WITHOUT DATA LOSS <https://www.carnaghan.com/knowledge-base/how-to-increase-the-length-of-a-character-varying-datatype-in-postgres-without-data-loss/>`_


How to agregate string values in a comma-separated values
------------------------------------------------------------------------

You can use the ``STRING_AGG()`` function to generate a list of
comma-separated values. Is an aggregate function that concatenates a
list of strings and places a separator between them. The function does
not add the separator at the end of the string.

The following shows the syntax of the function:

.. code:: sql

    STRING_AGG ( expression, separator [order_by_clause] )

It accepts two arguments and an optional ``ORDER BY`` clause.

- ``expression`` is any valid expression that can resolve to a
character string. If you use other types than character string type,
you need to explicitly cast these values of that type to the
character string type.

- ``separator`` is the separator for concatenated strings.

The next example uses the ``STRING_AGG()`` function to return a list of
actor’s names for each film from the film table:

.. code:: sql

    SELECT f.title,
           string_agg(
               a.first_name || ' ' || a.last_name,
               ',' ORDER BY a.first_name, a.last_name) as actors
      FROM film f
           INNER JOIN role r ON f.id_film = r.id_film
           INNER JOIN actor a USING r.actor_id = a.actor_id
     GROUP BY f.title;

Source: `PostgreSQL STRING_AGG() Function By Practical Examples <https://www.postgresqltutorial.com/postgresql-aggregate-functions/postgresql-string_agg-function/>`_

How to switch Databases
------------------------------------------------------------------------

Most Postgres servers have three databases defined by default:
``template0``, ``template1`` and ``postgres``. Databases ``template0``
and ``template1`` are skeleton databases that are or can be used by the
``CREATE DATABASE`` command, while ``postgres`` is the default database
you will connect to before you have created any other databases.

Once you have created another database you will want to switch to it in
order to create tables and insert data. Often, when working with servers
that manage multiple databases, you’ll find the need to jump between
databases frequently. This can be done with the ``\connect``
meta-command or its shortcut ``\c``:

.. code:: shell

    postgres=# \c sales
    You are now connected to database "sales" as user "ubuntu".
    sales=#


Cómo ver una lista de tablas desde el cliente 
------------------------------------------------------------------------

Con la orden ``\dt``.

.. code::

    sales=# \dt
    List of relations
    Schema | Name  | Type  | Owner
    --------+-------+-------+--------
    public | leads | table | ubuntu
    (1 row)
    sales=#


¿Qué es el ``information_schema``?
------------------------------------------------------------------------

Es un esquema de solo lectura en cada RDBMS compatible con SQL (incluido
PostgreSQL), que contiene :term:`metadatos` sobre la base de datos. A
diferencia del ``pg_catalog`` de PostgreSQL, ``information_schema`` sigue
los estándares SQL, lo que lo hace portátil en MySQL, MariaDB, SQL Server
y Oracle.

La tabla ``information_schema.tables`` nos proporciona información sobre
todas las tablas y vistas de la base de datos actual.

Fuentes:


Obtener información sobre las tabla existentes usando el esquema
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La siguiente consulta muestra todas las tablas y esquemas:

.. code:: sql

   SELECT table_schema, table_name, table_type
     FROM information_schema.tables
    WHERE table_schema NOT IN ('information_schema', 'pg_catalog')
    ORDER BY table_name;

El campo ``table_type`` es interesante, los posibles valores son
``BASE_TABLE`` y ``VIEW``. Con este campo podemos diferenciar las
tablas reales de las vistas.


Obtener información sobre los campos de una tabla
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La siguiente consulta nos devuelve información de los campos de una tabla:

.. code:: sql

    SELECT table_name, column_name, ordinal_position, data_type,
           is_nullable, column_default
      FROM information_schema.columns
     WHERE table_schema = 'public'
       AND table_name = 'users';

Podemos ver si un campo acepta valores nulos (``is_nullable``), si tiene
un valor por defecto, y el orden en que fue definido. También el tipo de
datos (``data_type``), y el máximo de caracteres permitidos para los
campos de tipos ``char`` o ``varvhar``, en ``character_maximun_length``,
precisión en los campos de tipo numérico, etc.

Obtener información de las restricciones (*constraints*)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Tenemos que consultar la tabla ``information_schema.table_constraints``
que nos da información de cualquier restricción o *constraint** que afecte
a una tabla, como ``PRIMARY KEY``, ``UNIQUE``, ``CHECK`` y/o ``FOREIGN
KEY``.  Esto nos permite:

* Identificar las reglas de integridad referencial aplicadas a la base de
  datos.

* Obtener información muy útil cuando se producen errores de inserción o
  actualización de los datos.

La consulta sería:

.. code:: sql

    SELECT constraint_name, table_name, constraint_type
      FROM information_schema.table_constraints
     WHERE table_schema = 'public';


También podemos usar ``information_schema.key_column_usage`` que nos da
información sobre Qué columnas están involucradas en *constraints*, como
claves primarias o claves foráneas.


Esto nos viene muy bien para representar diagramas E/R, por ejemplo.

La consulta:

.. code:: sql

    SELECT table_name, column_name, constraint_name
      FROM information_schema.key_column_usage
     WHERE table_schema = 'public'
       AND table_name = 'users';


La table ``information_schema.referential_constraints`` se centra solo en
las relaciones de tipo *foreing key* o claves foráneas. Es útil también
para realizar diagramas y para poder determinar relaciones de dependencia
entre tablas. Por ejemplo, si tenemos una tabla de municipios que depende
de una tabla de islas, eso significa que tenemos que actualizar primero la
tabla de islas, antes de actualizar la de municipios. Si lo hiciéramos al
revés, podría llegar un municipio de una isla nueva y daría error al
insertarla, ya que se rompería la integridad referencia.

Un ejemplo de consulta:

.. code::

    SELECT constraint_name, unique_constraint_name
      FROM information_schema.referential_constraints
     WHERE unique_constraint_schema = 'public';


Fuentes:

- https://www.postgresql.org/docs/current/information-schema.html

- https://chartio.com/resources/tutorials/how-to-list-databases-and-tables-in-postgresql-using-psql/

- https://www.cybrosys.com/research-and-development/postgres/how-to-use-postgresqls-information-schema-to-explore-your-database-structure-in-depth


How do you describe a table in PostgreSQL
------------------------------------------------------------------------

Usa la orden ``\d+``:

.. code::

    \d+ tablename

See the `Postgres Meta-Commands section <https://www.postgresql.org/docs/current/app-psql.html#APP-PSQL-META-COMMANDS>`_ of the manual for more info.

Source: `StackOVerflow Questions 109325 <https://stackoverflow.com/questions/109325/postgresql-describe-table>`__


How to change the User password
------------------------------------------------------------------------

For most systems, the default Postgres user is ``postgres`` and a
password is not required for authentication. Thus, to add a password, we
must first login and connect as the postgres user:

.. code:: shell

    $ sudo -u postgres psql

With a connection now established to Postgres at the psql prompt, issue
the ALTER USER command to change the password for the postgres user:

.. code:: sql

    ALTER USER postgres PASSWORD 'myPassword';

If successful, Postgres will output a confirmation of ``ALTER ROLE`` as
seen above.

Source: `How to set the default user password in PostgreSQL <https://chartio.com/resources/tutorials/how-to-set-the-default-user-password-in-postgresql/>`_.


No usar nunca mayúsculas en los nombres de los campos ni tablas
------------------------------------------------------------------------

*Postgres* convierte internamente todos los nombres de tablas,
funciones o columnas a minúsculas, a no ser que se especifiquen entre
comillas dobles. Por ejemplo, si creamos la tabla ``Foo``, internamente
se creará una tabla ``foo``, Pero si creamos una tabla ``"Bar"`` si que
se respeta la capitalización PostgreSQL.

Todos estos ejemplos funcionan sin problema:

.. code:: sql

    select * from Foo;
    select * from foo;
    select * from "Bar";

Todos estos darían problemas (Table no encontrada):

.. code:: sql

    select * from "Foo";
    select * from Bar;
    select * from bar;

Asi que es mejor limitarse a usar los caracteres de la
``a`` a la ``z``, los dígitos del ``0`` al ``9`` y el
carácter subrayado, ``_``, y así nos ahorramos tener que
entrecomillar nada.

Fuente: `Don’t Do This on PostgreSQL <https://wiki.postgresql.org/wiki/Don't_Do_This#Don.27t_use_upper_case_table_or_column_names>`_


Como saber los parámetros de conexión desde dentro
------------------------------------------------------------------------

Una vez conectado, podemos comprobar los datos de la conexión con el
siguiente comando:

.. code::

    \conninfo

Qué daría algo similar a:

.. code::

   You are connected to database "sammy" as user "sammy" via socket in "/var/run/postgresql" at port "5432".

Fuente:

-  `How To Install PostgreSQL on Ubuntu 20.04 <https://www.digitalocean.com/community/tutorials/how-to-install-postgresql-on-ubuntu-20-04-quickstart>`_


Cómo hacer una copia de seguridad de una base de datos PostgreSQL
-----------------------------------------------------------------

La mejor forma es usando la utilidad ``pg_dump``:

.. code:: shell

    pg_dump --format=custom --username $DATABASE_USER -c $DATABASE_NAME > database.pgdump

Existen varios formatos, que se pueden especificar con el flag ``-F`` o
``--format``. Con el valor ``sql`` obtenemos la exportación en forma de
sentencias SQL. Con ``custom`` obtenemos un formato binario, que no
podemos leer directamente pero en cambio es mucho más rápido y el
fichero resultante es más pequeño, ya que está comprimido. Las opciones
``-U``/``--username`` especifican el usuario, como es lógico. La opción
``-c``/``--clean`` hace una importación limpia, es decir, elimina todos
los objetos (*drop*) antes de volver a crearlos.


¿Cómo pasarle la contraseña a pg_dump?
------------------------------------------------------------------------

Crea un fichero ``.pgpass`` en el directorio ``HOME`` del usuario que va
a ejecutar el programa ``pg_dump``.

El formato de este fichero es:

.. code::

    hostname:port:database:username:password

Por ejemplo:

.. code::

    localhost:5432:mydbname:postgres:mypass

**Importante**: poner el fichero e nodo ``0600`` (Solo el propietario
puede leer y modificar). Si no tiene este modo, ``pg_dump`` lo ignorará.

.. code:: shell

    chmod 600 ~/.pgpass

Fuente: `bash - How to pass in password to pg_dump? - Stack Overflow <https://stackoverflow.com/questions/2893954/how-to-pass-in-password-to-pg-dump>`_


Cómo listar las secuencias en PostgreSQL
------------------------------------------------------------------------

Hay varias formas de listar las secuencias (*sequences*) en *Postgres*.

Usando usa sentencia SQL:

.. code:: sql

    SELECT sequence_schema, sequence_name
      FROM information_schema.sequences
     ORDER BY sequence_name

O, si estamos usando ``psql``, con el comando ``\ds``.

.. code::

    \ds

    List of relations
    Schema |                 Name                 |   Type   |   Owner
    --------+--------------------------------------+----------+------------
    public | acepcion_etiquetas_id_seq            | sequence | jileon_acl
    public | acepcion_id_acepcion_seq             | sequence | jileon_acl
    public | acl_anexo_id_anexo_seq               | sequence | jileon_acl
    public | acl_categoria_id_categoria_seq       | sequence | jileon_acl
    public | acl_cita_id_cita_seq                 | sequence | jileon_acl
    public | acl_contacto_id_contacto_seq         | sequence | jileon_acl
    public | acl_enlace_id_enlace_seq             | sequence | jileon_acl

Fuentes:

- `How to list sequences in PostgreSQL database <https://soft-builder.com/how-to-list-sequences-in-postgresql-database/>`_

- `PostgreSQL Sequences <https://www.postgresqltutorial.com/postgresql-tutorial/postgresql-sequences/>`_


Cómo restaurar una base de datos PostgreSQL
------------------------------------------------------------------------

Si tenemos una copia de la base de datos realizados con ``pgdump``,
podemos recuperarla con ``psql`` si esta en formato sql:

.. code:: shell

    psql -U username -f backupfile.sql

O con ``pg_restore``, si está en formato ``custom``:

.. code:: shell

    pg_restore -d db_bame path/to/dump/filenane -U db_user


Sobre la intercalación (*collation*) en postgreSQL
--------------------------------------------------

Ordenar, compara y agrupar textos no es tan sencillo como parece.
Asegurarse de usar `es_ES` o `es_ES.utf8` como *collation*. Si puede ser
como valor por defecto de la base de datos. Esto puede ser complicado si
la base de datos se creó con otra codificación/intercalación. En ese
caso se puede volver a definir la codificación y/o intercalación para
determinados campos.

El término **intercalación** (*collation*) se refiere a las reglas que
se deben usar para la ordenación, comparación y agrupación de textos. La
simple ordenación numérica normalmente no es capaz de resolver
diferentes aspectos de este problema.

Por ejemplo, ¿se deben presentar primero las palabras que empiezan por
mayúsculas que las que empiezan por minúsculas? (Es decir, las letras
``A`` y ``a`` deben ser consideradas iguales, o debe primar una sobre la
otra? En ese caso, ¿Cuál? ¿Y entre las letras ̀a ̀ y ``á``? Si usáramos
solo el código Unicode entonces ``a`` (Unicode 97 - ``0x0061``) es muy
diferente de ``á`` (Unicode 225 - ``0x00E1``). ¿Qué hay de las letras
``ch`` y ``ll``? ¿Son letras diferentes y, por tanto, en un diccionario
deberían encontrarse en secciones separadas?

.. note:: "Sobre CH y LL"

    En el caso del Español, tanto la `ch` como la `ll` dejaron de
    considerarse letras individuales en la Ortografía de la lengua
    española de **2010**. Esto no significa, claro está, que
    desaparezcan de la escritura: simplemente, dejan de considerarse
    letras del abecedario.

Las recomendaciones de la UOC para la intercalación en Español incluyen:

- Las palabras con **guion o apóstrofo** se clasifican **como si no lo
  tuvieran**. En el caso de palabras que solo se distinguen porque una
  tiene guión y la otra no, esta va en primer lugar.

- Las palabras que llevan **tilde o diéresis** suelen clasificarse
  **como si no la llevasen**. En el caso de palabras que solo se
  distinguen por la tilde o la diéresis (sea porque una lleva alguno de
  estos signos y la otra no, sea porque los llevan diferentes), el orden
  de clasificación es el siguiente:

  - primero sin tilde
  
  - segundo con tilde
  
  - tercero con diéresis

- Las **mayúsculas y minúsculas** se **igualan**. En el caso de que dos
  palabras coincidan en sus caracteres excepto en el hecho de tener una
  la primera letra minúscula y la otra mayúscula, esta se suele ordenar
  después de aquella.

Por defecto, PostgreSQL solo tiene como intercalaciones disponibles,
``default``, ``C``, y ``POSIX``. Estas intercalaciones solo están bien
para angloparlantes. Lo bueno es que la instalación del servidor mirará
las intercalaciones disponibles como variaciones locales en el sistema
operativo, y las incorporará automáticamente. Por tanto, si el S.O.
sobre el que está ejecutándose tiene soporte para Español, entonces el
servidor de PostgreSQL también lo tendrá.

Estas reglas están codificadas correctamente en la codificación
``modern_spanish_ci_as``. Donde ``modern`` indica que no consideramos
``ch`` o ``ll`` como letras separadas, ``ci`` indica que no distingue
entre las mayúsculas y las minúsculas (Es decir, que considera que
**no** son letras diferentes) y ``as`` indica que tenga en cuenta los
acentos.

En PostgreSQL, la intercalación y el *encoding* de una Base de Datos no
se puede cambiar de forma trivial, y habitualmente implica reconstruir
toda la Base de Datos, ya que afecta a cómo se almacenan internamente
los datos. Cómo mínimo habría que exportar, reconstruir tablas, e
importar de nuevo. No vale con modificar directamente las tablas del
sistema.

A estas alturas, la codificación esta claro que debería ser, a no ser
que hubiera razones muy poderosas en contra, UTF-8.

Podemos averiguar tanto el *encodig* como la intercalación usada en una
instancia de PostgreSQL con el metacomando ``\l``, que nos produciría
una tabla similar a esta:

.. code::

    Name       |     Owner    | Encoding |   Collate   |    Ctype    |         Access privileges
    -----------+--------------+----------+-------------+-------------+-----------------------------------
    bbdd       | bbdd_user    | UTF8     | en_US.UTF-8 | en_US.UTF-8 | =Tc/bbdd_user                 
    parcanweb  | parcanweb    | UTF8     | en_US.UTF-8 | en_US.UTF-8 |
    postgres   | postgres     | UTF8     | en_US.UTF-8 | en_US.UTF-8 |
    pycheck    | pycheck_user | UTF8     | en_US.UTF-8 | en_US.UTF-8 | =Tc/pycheck_user

Independientemente del cliente que utilicemos, podemos saber cuál es el
codificador de caracteres que tenemos asignado en el servidor PostgreSQL
y en el cliente con la instrucción ``SHOW``.

Para conocer el *encoding* establecido en el servidor PostgreSQL,
debemos de ejecutar la siguiente sentencia:

.. code:: sql

    SHOW server_encoding;

Para saber el *encoding* que está utilizando el cliente que estamos
usando, ejecutamos esta otra:

.. code::

    SHOW client_encoding;

Obviamente, lo óptimo es que en todos los casos estemos usando la misma
codificación e intercalado, para evitar conversiones ineficaces.

Fuentes:

- `Collations - Wikipedia <https://en.wikipedia.org/wiki/Collation>`_

- `Ordenación alfabética - Lengua y estilo de la UOC <https://www.uoc.edu/portal/es/servei-linguistic/convencions/ordenacio-alfabetica/index.html>`_

- `Collations in postgres <https://pganalyze.com/blog/5mins-postgres-collations>`_

- `How collation works \| Peter Eisentraut <https://peter.eisentraut.org/blog/2023/03/14/how-collation-works>`_

- `PostgreSQL: Documentation: 15: 24.2. Collation Support <https://www.postgresql.org/docs/15/collation.html>`_

- `Collations in PostgreSQL: The Good, the bad and the ugly <https://www.postgresql.eu/events/pgconfeu2022/sessions/session/4040/slides/337/Collationsdocs/notes-on-postgresql.md20indocs/notes-on-postgresql.md20PostgreSQLdocs/notes-on-postgresql.md20-docs/notes-on-postgresql.md20Thedocs/notes-on-postgresql.md20good,docs/notes-on-postgresql.md20thedocs/notes-on-postgresql.md20baddocs/notes-on-postgresql.md20anddocs/notes-on-postgresql.md20thedocs/notes-on-postgresql.md20uglydocs/notes-on-postgresql.md20-docs/notes-on-postgresql.md20Tobiasdocs/notes-on-postgresql.md20Bussmann.pdf>`_


Cómo cambiar la intercalación usada en un campo de una tabla *Postgres*
------------------------------------------------------------------------

Aunque no podemos cambiar la intercalación por defecto de una base de
datos de forma sencilla, podemos definirla de nuevo para determinados
campos, con la siguiente sentencia ``DDL``:

.. code:: sql

   alter table nombre_tabla
         alter column nombre_campo
         set data type VARCHAR(75) COLLATE "es_ES";

Obviamente, la intercalación recomendada para español es ``es_ES``.


Cómo entender los *tablespaces* en PostgreSQL
------------------------------------------------------------------------

PostgreSQL introdujo el concepto de **tablespaces** en la versión 8. En
PostgreSQL, un *tablespace* es un enlace a una directorio en el sistema
de ficheros. Funciona como un contenedor para todos los demás objetos,
como tablas, índices, etc.

Hay muchos escenarios donde esta capacidad resulta útil. Por ejemplo, si
nos quedamos sin espacio adicional en el almacenamiento por defecto,
podemos crear un *tablespace* en otro disco con capacidad libre. Otro
caso de uso puede ser el que seamos conscientes de diferentes patrones
de uso para diferentes objetos o bases de datos, y usemos los
*tablespaces* para mejorar el rendimiento. Por ejemplo, si sabemos que
una tabla va a ser usada masivamente, podemos alojar en un *tablespace*
que este sobre un disco más rápido.


Vistas materializadas en PostgreSQL
------------------------------------------------------------------------

Las **vistas materializadas** (*Materialized views*) en PostgreSQL
proporcionan los mismos resultados que una vista normal, pero persisten
los resultado en una estructura de datos similar a una tabla. Para crear
una vista materializada hacemos:

.. code:: sql

    CREATE MATERIALIZED VIEW mymatview AS SELECT * FROM mytab;

Esto crea aparentemente una tabla ``mymatview``, pero a diferencia de
una tabla normal, esta tabla **no puede ser modificada directamente**.
La consulta realizada originalmente para crear la vista se mantiene
internamente, de forma que es posible refrescar la vista con la orden:

.. code:: sql

    REFRESH MATERIALIZED VIEW mymatview;

La información sobre la vista almacenada en el catálogo del sistema es
igual que la de cualquier otra tabla, por lo que para el usuario, una
vista materializada es igual que cualquier otra relación. Cuando se
accede a ella, los datos se toman directamente, como si fuera una tabla.
La definición de la vista solo se usa para la carga inicial de los
datos.

Dado que los accesos son locales, la velocidad de acceso es normalmente
mucho mayor que acceder directamente a la tabla original o a una vista
normal. El inconveniente es que es posible que los datos almacenados no
estén actualizados en todo momento. Según la importancia que pueda tener
este desfase, hay que programar la actualización de la vista
materializada. Esto puede variar desde un proceso periódico que
refresque la vista a intervalos fijos de tiempo, a la implementación de
*triggers* que refresquen la vista cuando se modifiquen las tablas
originales.

Por ejemplo, supongamos que tenemos la siguiente tabla de pedidos:

.. code:: sql

    CREATE TABLE invoice (
        invoice_no    integer        PRIMARY KEY,
        seller_no     integer,       -- ID of salesperson
        invoice_date  date,          -- date of sale
        invoice_amt   numeric(13,2)  -- amount of sale
    );

Si quisiéramos presentar una gráfica diaria con los ventas acumuladas
por vendedor, podríamos crear la siguiente vista materializada:

.. code:: sql

    CREATE MATERIALIZED VIEW sales_summary AS
        SELECT seller_no,
               invoice_date,
               sum(invoice_amt)::numeric(13,2) as sales_amt
          FROM invoice
         WHERE invoice_date < CURRENT_DATE
         GROUP BY seller_no, invoice_date;

    CREATE UNIQUE INDEX sales_summary_seller
        ON sales_summary (seller_no, invoice_date);


Nota: Obsérvese la creación de un índice especifico para realizar la
consulta, lo que hará el acceso y filtrado aun más rápido.

Podemos programar un trabajo para actualizar la vista cada noche, que
simplemente debe ejecutar:

.. code:: sql

    REFRESH MATERIALIZED VIEW sales_summary;

-  Fuente: `PostgreSQL: Documentation: 17: 39.3. Materialized Views <https://www.postgresql.org/docs/current/rules-materializedviews.html>`_


¿Qué es Apache Age?
------------------------------------------------------------------------

Es una extensión a PostgreSQL que permite el uso y consulta de grafos,
junto con los sistemas de consulta relacionales ya incluidos en *Postgres*.

- `Apache AGE Homepage <https://age.apache.org/>`_


Cómo hacer que PostgreSQL escuche en otro puerto diferente
------------------------------------------------------------------------
    
Por defecto, PostgreSQL acepta conexiones entrantes en el puerto
:math:`5432`.  Esto se define en el fichero de configuración
``postgresql.conf``, que controla este y otros valores de configuración
del servidor. Este fichero está ubicado normalmente en
``/etc/postgresql/16/main`` o ``/etc/postgresql/12/main``.

Para que se acepte el cambio, si el servisor está ejecutanose, hay que
bajar y subir el servicio con ``systemctl restart postgresql``.
