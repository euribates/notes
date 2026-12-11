Git
========================================================================

.. tgas:: development, cli, devops, git

.. contents:: Relación de contenidos
    :depth: 3

.. index:: single: Git

Qué es Git
------------------------------------------------------------------------

**Git** es un sistema de control de versiones distribuido (DVCS, por sus
siglas en inglés).  Un sistema de control de versiones (VCS) es un
conjunto de herramientas que realiza un seguimiento del historial de un
grupo de archivos. Esto significa que puedes indicarle que guarde el
estado de tus archivos en cualquier momento dado. Posteriormente, puedes
seguir editando los archivos y guardar también ese nuevo estado. En Git, a
esta acción de guardar el estado se le llama realizar un *commit*.

Al realizar un *commit* en Git, añades un mensaje que explica, de forma
general, qué cambios has introducido. Git te permite consultar el
historial de todos los *commits* realizados, junto con sus respectivos
mensajes. Esto proporciona un registro útil del trabajo efectuado y
resulta de gran ayuda para identificar cuándo se introdujo un error (o
*bug*) en el sistema. Además Git permite comparar archivos entre
distintos *commits*.

Distribuido, en este contexto de sistemas de control de veriones,
significa que Git no depende de un servidor central que contenga la
versión «definitiva» del repositorio; en su lugar, todos los usuarios
disponen de una copia completa del mismo. Esto significa que lograr que
todos los desarrolladores estén en sintonía puede resultar complicado en
ocasiones; sin embargo, también implica que los desarrolladores pueden
trabajar sin conexión la mayor parte del tiempo, conectándose a otros
repositorios únicamente cuando necesitan compartir su trabajo.

Aunque muchos desarrolladores utilizan GitHub como un repositorio central
del cual todos deben obtener el código, lo cierto es que Git no impone ese
funcionamiento; simplemente resulta práctico, en determinadas
circunstancias, contar con un punto central para compartir el código.
Incluso al utilizar GitHub, el repositorio completo sigue estando
almacenado en cada uno de los repositorios locales.


Qué es el área de preparación (*staging area*)
------------------------------------------------------------------------

A diferencia de otros sistemas de control de versiones, Git cuenta con un
**área de preparación** (también denominad *índex*). Esta área es el
mecanismo que utiliza Git para realizar un seguimiento de los cambios que
deseas incluir en tu próxima confirmación (*commit*).

Cuando ejecutamos `git add hello.py`, por ejemplo, le indicamos a Git que
queríamos trasladar el nuevo archivo `hello.py` al área de preparación.
Este cambio quedó reflejado al ejecutar `git status`: el archivo pasó de
la sección de «archivos no rastreados» (*untracked*) a la sección de
«cambios a confirmar» (*to be committed*).

El área de preparación refleja el contenido exacto que tenía el archivo en
el momento en que se ejecutó `git add`. Si se modifica de nuevo, el
archivo aparecerá tanto en la sección de cambios preparados (*staged*)
como en la de cambios no preparados (*unstaged*) dentro de la salida de
`git status`.

En cualquier momento, mientras trabajas con un archivo en Git (suponiendo
que ya se ha confirmado al menos una vez), pueden existir tres versiones
distintas del mismo:

- la versión que tienes en tu disco duro y que quizá estás editando;

- una versión previa que Git ha almacenado en el área de preparación; 

- la última versión registrada en el repositorio.

Estas tres pueden ser versiones distintas del archivo. Al trasladar los
cambios al área de preparación y realizar una confirmación (*commit*),
**todas estas versiones vuelven a sincronizarse**.

Cómo actualizar una rama, tanto en local como en remoto
------------------------------------------------------------------------

Para actualizar una etiqueta en el repositorio local, primero tenemos
que localizar el nuevo *commit* al que queremos que apunte. Para esto es
muy útil el comando ``git log --oneline`` que mostrará el *hash code* de
cada *commit* y las etiquetas que hubiera.

Cuando hayamos localizado el *commit*, haremos:

.. code:: shell

    git tag -f <tag_name_to_update> <hash_code_new_commit>

Para actualizar la rama remota:

.. code:: shell

    git push origin <tag> -f

La opción ``-f`` fuerza a redefinir el *tag* en el origin, si ya
estuviera definido.

Fuente: `Toolsqs - Git Delete Tag and Git Update
Tag <https://www.toolsqa.com/git/git-delete-tag/>`__

How to Configure Git to handle line endings
-------------------------------------------

Every time you press return on your keyboard you insert an invisible
character called a line ending. Different operating systems handle line
endings differently. When you’re collaborating on projects with Git and
GitHub, Git might produce unexpected results if, for example, you’re
working on a Windows machine, and your collaborator has made a change in
OS X.

You can configure Git to handle line endings automatically so you can
collaborate effectively with people who use different operating systems.

The ``git config core.autocrlf`` command is used to change how Git
handles line endings. It takes a single argument.

On Linux, you simply pass ``input`` to the configuration. For example:

.. code:: shell

    $ git config --global core.autocrlf input

# Configure Git to ensure line endings in files you checkout are correct for Linux

.. warning:: Refreshing a repository after changing line endings

    When you set the ``core.autocrlf`` option or commit a ``.gitattributes``
    file, you may find that Git reports changes to files that you have not
    modified. Git has changed line endings to match your new
    configuration.

    To ensure that all the line endings in your repository match your new
    configuration, backup your files with Git, delete all files in your
    repository (except the ``.git`` directory), then restore the files all at
    once.

-  Source: `Configurinf git to handle line
encodings <https://docs.github.com/en/github/using-git/configuring-git-to-handle-line-endings>`__

Cómo mostrar diferencias entre ficheros locales, el repo o el *stage*
---------------------------------------------------------------------

-  ``git diff`` muestra las diferencias entre los ficheros locales y lo
que haya en el *stage*.

-  ``git diff --cached`` muestra las diferencias entres los ficheros en
el *stage* y la versión previa en el repositorio.

-  ``git diff HEAD`` muestra todas las diferencias, tanto de ficheros
modificados como de ficheros en el *stage*.

Cómo mostrar una versión gráfica del log que visualize las ramas
----------------------------------------------------------------

Este es el camino:

.. code:: shell

    git log --oneline --all --graph --decorate=full

-  Fuente: `Git branch name - case sensitive or
insensitive? <https://stackoverflow.com/questions/38493543/git-branch-name-case-sensitive-or-insensitive>`__

Special Files (mark some files as binary files)
-----------------------------------------------

You may need to mark certain files as binary files so that git knows to
ignore them and **doesn’t produce lengthy diffs**. Git has a
``.gitattributes`` file for just this purpose. In a *Javascript*
project, you may want to add your ``yarn-lock.json`` or
``package-lock.json`` so that Git doesn’t try to diff them every time
you make a change.

Obtener una versión del histórico basándose en la fecha:
------------------------------------------------------------------------

Hay dos métodos:

Checkout por fecha usando *reflog*
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Se puede hacer un *checkout* a un *commit* específico en un momento
determinado usando este formato, usando ``rev_parse``:

.. code:: shell

    git checkout 'master@{2021-02-26 13:37:00}'

Más detalles en
`git-rev-parse <http://linux.die.net/man/1/git-rev-parse/>`__.

.. warning::  Solo para cambios enteriores a 90 días

    Esta operación usa el método ``reflog`` para encontrar el *commit* que
    cumpla la condicion en la historia local del repositorio. Pero por
    defecto estas entradas caducan a los **90 días**, asi que está técnica
    solo puede retroceder ese tiempo.

Checkout por fecha usando *rev-list*
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La otra opción, que no usa *reflog* y por tanto no tiene la limitación
de los 90 días, es ``rev-list``, que es un poco más prolija:

.. code:: shell

    git checkout `git rev-list -n 1 --first-parent --before="2021-02-26 13:37" master`

Atención al *flag* ``--first-parent``, que trabajara solo con tu historial
sin prestar atención a otras versiones incorporadas por ``merge``; esto es
normalmente lo que se quiere.


Cómo obtener un listado de ficheros borrados
------------------------------------------------------------------------

Este es el camino:

.. code:: shell

    git log --diff-filter=D --summary | grep delete

Si estás buscando un fichero en concreto:

.. code:: shell

    git log --diff-filter=D --summary | grep delete | grep <filename>


Cómo encontrar un fichero borrado en el histórico
------------------------------------------------------------------------

Si no sabes la ruta completa, se puede usar:

.. code:: shell

    git log --all --full-history -- **/thefile.*

Si sabes la ruta completa, mejor usar:

.. code:: shell

    git log --all --full-history -- <path-to-file>

Ambos comando mostrará una lista completa de todos los *commits*, en todas
las ramas, que han tocado eso fichero. Una vez localizado la versión que
te interesa, puede visualizar su contenido con:

.. code:: shell

    git show <SHA> -- <path-to-file>

O recuperarla con:

.. code:: shell

    git checkout <SHA>^ -- <path-to-file>

.. warning::

    **Observese el símbolo potencia** (``^``), que nos devuelve
    el *checkout* **anterior** al identificado, porque en este, el fichero
    ya se ha borrado, y no podemos acceder a su contenido, tenemos que ir
    al anterior.


Make Git branch command do NOT behaves like ‘less’ (Do not paginate results)
----------------------------------------------------------------------------

This is a default behavior change introduced in Git 2.16.

You can turn paged output for git branch back off by default with the
``pager.branch`` ``config`` setting:

.. code:: shell

    git config --global pager.branch false

Cómo revisar de forma interactiva los cambios antes de ser confirmados
----------------------------------------------------------------------

Con el comando ``git add -p`` podemos revisar los cambios producidos
antes de cada fichero, y aprobar o no la incorporación de los mismos al
*commit* actual.

Algunos comandos git útiles
----------------------------------------------------------------------

-  ``git commit -a`` Stages files automatically.

-  ``git log -p`` Produces patch text.

-  ``git show`` Shows various objects.

-  ``git diff`` Is similar to the Linux ``diff`` command, and can show
the differences in various commits.

-  ``git diff --staged`` An alias to –cached, this will show all staged
files compared to the named commit.

-  ``git mv`` Similar to the Linux ``mv`` command, this moves a file.

-  ``git rm`` Similar to the Linux ``rm`` command, this deletes, or
removes a file.

-  ``git remote`` lista los repositorios remotos

-  ``git remote -v`` lista los repositorios remotos con información
adicional

-  ``git remote show <name>`` Describes a single remote repo.

-  ``git remote update`` Fetches the most up-to-date objects.

-  ``git fetch`` Downloads specific objects.

-  ``git branch -r`` Lists remote branches; can be combined with other
branch arguments to manage remote branches

Cómo renombrar una rama en Git
------------------------------------------------------------------------

If you have named a branch incorrectly **AND** pushed this to the remote
repository, follow these steps before any other developers get a chance
to jump on you and give you shit for not correctly following naming
conventions.

Step 1. Rename your local branch.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If you are on the branch you want to rename:

.. code:: shell

    git branch -m new-name

If you are on a different branch:

.. code:: shell

    git branch -m old-name new-name

Step 2. Delete the old-name remote branch / push the new-name local branch
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: shell

    git push origin :old-name new-name

Step 3. Reset the upstream branch for the new-name local branch.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Switch to the branch and then:

.. code:: shell

    git push origin -u new-name

Or you as a fast way to do that, you can use these 3 steps: command in
your terminal:

.. code:: shell

    git branch -m old_branch new_branch         # Rename branch locally
    git push origin :old_branch                 # Delete the old branch
    git push --set-upstream origin new_branch   # Push the new branch, set local branch to track the new remote

Cómo incorporar cambios de otra rama (Por ejemplo, ``main`` a ``dev``)
------------------------------------------------------------------------

La forma más sencilla es cambiarse a la rama de destino y realizar un
``merge``` con la rama que tiene los cambios que queremos incorporar:

.. code:: shell

    git switch dev
    git merge origin/main


Cómo listar las ramas que se pueden borrar de forma segura
------------------------------------------------------------------------

Este es el camino:

.. code:: shell

    git checkout main # or whatever branch you might compare against
    git branch --no-merged
    git branch --merged

De la documentación de Git sobre ramas:

   With ``--merged``, only branches merged into the named commit (i.e. the
   branches whose tip commits are reachable from the named commit) will be
   listed. With ``--no-merged``, only branches not merged into the named
   commit will be listed. If the argument is missing it defaults to HEAD
   (i.e. the tip of the current branch).


Almacenado temporal (*Stashing*)
------------------------------------------------------------------------

A menudo mientras estamos trabajando en una rama, se hace necesario
cambiar a otra, para un cambio puntual o por lo que sea. El problema es
que tenemos muchos cambios en local que todavía no están maduros para ser
subidos, porque están a medias. La solución a este problema es el comando
``stash``

Con esta operación, se cogen todos los cambios pendientes en el directorio
de trabajo -Todos los ficheros que han sido modificados- y los salva en un
*stack* o pila de estados temporales que pueden ser recuperados en
cualquier momento.

Con el comando:

.. code:: shell

    git stash list

Obtenemos un listado de la pila de estados.

Para añadir el estado actual a la pila, haremos:

.. code:: shell

    git stash push

O, más sencillo aún, simplemente:

.. code:: shell

    git stash

Y para recuperar uno de estos estados temporales en el directorio de
trabajo, haremos:

.. code:: shell

    git stash pop

Para recuperar el último estado que se haya guardado en la pila. Si
queremos recuperar un estado distinto del que está en la parte superior de
la pila, tenemos que usar el comando ``list`` para saber el índice que
ocupa, y pasarle ese número al comando ``git stash pop``.

Por defecto, un *stash* aparece listado como «WIP on <nombre_de_la_rama>
...», pero es posible añadir un mensaje más descriptivo desde la línea de
comandos al crearlo.


Descartar los cambios locales y obtener la última versión de un archivo
------------------------------------------------------------------------

El método depende de si ya se ha realizado un *commit* o no.

Si no se ha hecho el *commit* todavía
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Cuando se ha hecho un cambio, pero no se ha añdido al arbol de cambios con
*commit*, Git tiene un sistema sencillo para descartar esos cambios.

En este momento, tenemos tres opciones:

- **Descartar todos los cambios locales, pero almacenarlos para un posible
  uso posterior**:

.. code:: shell

    git stash

- **Descartar definitivamente los cambios de un fichero**:

.. code:: shell

    git checkout -- <filename

- **Descartar definitivamente los cambios de todos los ficheros**:

.. code:: shell

    git reset --hard

Se recomienda usar la primera opcion, almacenar el estado temporalmente en
el *stash*. Siempre se puede borrar este estado temporal más adelante.

Hacer un *diff* con la versión previa de un fichero
------------------------------------------------------------------------

Este es el camino:

.. code:: shell

    git diff HEAD@{1} <filename>

El añadido ``@{1}`` significa "La versión previa relativa al *commit* que
estoy especificando", que en este caso es ``HEAD``, es decir, el último
**commit** (A no ser que esté *detached*, ver :ref:`what-is-head`. 

.. warning:: Hay un montón de manera distintas y maravillosas de
   especificar *commits*. Véase `Especificando revisiones`_ para más
   detalles.


Cómo borrar ramas en Git
------------------------------------------------------------------------

Cómo borrar una rama local
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code:: shell

    git branch -d pruebas

Con el indicador ``-d`` indicamos el nombre de la rama a borrar. Si la
rama tuviera ficheros modificas no nos dejará borrarla, a no ser que lo
forcemos con el indicador ``-f``. Obviamente esto hay que hacerlo con
cuidado porque implica la posibilidad de perder información.

Tampoco nos dejará borrarla si existe referencias a ella, por lo que si
la rama también existe en el remoto, es recomendable borrarla primero en
el remoto y luego borrar la local con ``-d``. Si por lo que fuera se
quiere mantener la rama remota pero borrar la local, se puede hacer
usando el *flag* ``-D``.

Cómo borrar una rama remota
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Para borrar una rama remota se usa el comando *push* con el indicador
``--delete``:

.. code:: shell

    git push origin –delete pruebas

To learn more about code review
-------------------------------

-  `GitHub style guide <http://google.github.io/styleguide/>`__
-  `About Pull Request
Reviews <https://help.github.com/en/articles/about-pull-request-reviews>`__
-  `The perfect code review
process <https://medium.com/osedea/the-perfect-code-review-process-845e6ba5c31>`__
-  `What is code
review <https://smartbear.com/learn/code-review/what-is-code-review/>`__
-  https://arp242.net/diy.html
-  https://help.github.com/en/articles/closing-issues-using-keywords
-  https://help.github.com/en/articles/setting-guidelines-for-repository-contributors

How to learn about CI/CD
------------------------

Check out the following links for more information:

-  https://www.infoworld.com/article/3271126/what-is-cicd-continuous-integration-and-continuous-delivery-explained.html
-  https://stackify.com/what-is-cicd-whats-important-and-how-to-get-it-right/
-  https://docs.travis-ci.com/user/tutorial/
-  https://docs.travis-ci.com/user/build-stages/

.. todo:: Traducir


Cómo trabajar con etiquetas en Git
------------------------------------------------------------------------

Al igual que la mayoría de los sistemas de control de versiones (VCS), Git
permite etiquetar puntos específicos en el historial de un repositorio por
considerarlos importantes. Por lo general, esta funcionalidad se utiliza
para marcar hitos de lanzamiento (``v1.0``, ``v2.0``, etc.).

Listar las etiquetas existentes en Git es muy sencillo. Basta con ejecutar
``git tag`` (opcionalmente con ``-l`` o ``--list``):

.. code:: shell

    $ git tag
    v1.0
    v2.0

Este comando muestra las etiquetas en orden alfabético; el orden en el que
se muestran no tiene una importancia real. También es posible buscar
etiquetas que coincidan con un patrón determinado, pudiendo especificar el
comodín ``*`` para obtener resultados parciales (En este caso, es
obligatorio el uso del *flag* ``-l``

Tipos de etiquetas en Git
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Git soporta dos tipos de etiquetas, **ligeras** (*lightweight*) y
**anotadas** (*annotated*).

Las etiquetas ligeras son como una rama que nunca cambia. Básicamente solo
un nombre que apunta un *commit* especifico.

Las etiquetas anotadas son un poco más complejas: Se almacenan en la base
de datos de git como objetos completos, con su identificador del creador,
correo electrónico y fecha. También tiene un mensaje de texto, y puede ser
firmadas y verificadas usando *GNU Privacy Guard* (:term:`GPG`). Es recomendable
usar las etiquetas anotadas ya que contienen toda esta información, pero
si solo se quiere marcar un determinado punto de la historia, sin más, las
etiquetas ligeras se pueden usar perfectamente.

Para crear la etiqueta anotado usamos el sub-comando ``tag``, con el
*flag* ``-a`` *de *annotated*):

.. code:: shell

    $ git tag -a v1.4 -m "my version 1.4"
    $ git tag
    v0.1
    v1.3
    v1.4

El *flag* ``-m`` especifica el mensaje, que se almacena junto con la
etiqueta.  Si no se especifica, al ser obligatorio para las etiquetas
anotadas, Git invocará un editor para que escribas el valor que deseemos.

Para ver el menaje y el resto de la información asociada a la etiqueta
usamos el comando ``show``:

.. code:: shell

    $ git show v1.4
    tag v1.4
    Tagger: Menganito <menganito@invent-email.com>
    Date:   Sat May 3 20:19:12 2014 -0700

    my version 1.4

    commit ca82a6dff817ec66f44342007202690a93763949
    Author: Fulanito <fulanito@invent-email.com>
    Date:   Mon Mar 17 21:52:11 2008 -0700

.. code:: shell

    $ git tag v1.4-lw
    $ git tag
    v0.1
    v1.3
    v1.4
    v1.4-lw
    v1.5

Si usamos el comando ``show``, vemos que carece de toda la información
que se incluía con las tarjetas: 

.. code:: shell

    $ git show v1.4-lw
    commit ca82a6dff817ec66f44342007202690a93763949
    Author: Scott Chacon <schacon@gee-mail.com>
    Date:   Mon Mar 17 21:52:11 2008 -0700

.. warning:: Las etiquetas son locales por defecto

   Por defecto, el comando ``git push`` **no transfiere las etiquetas a
   los servidores remotos**. Se debe enviar de forma explícita al servidor
   una vez que las hayas creado. Este proceso es similar al de compartir
   ramas remotas: puedes ejecutar ``git push origin
   <nombre-de-la-etiqueta>``:

    .. code:: shell

        $ git push origin v1.5
        Counting objects: 14, done.
        Delta compression using up to 8 threads.
        Compressing objects: 100% (12/12), done.
        Writing objects: 100% (14/14), 2.05 KiB | 0 bytes/s, done.
        Total 14 (delta 3), reused 0 (delta 0)
        To git@github.com:schacon/simplegit.git
        * [new tag]         v1.5 -> v1.5

Para borrar una etiqueta en nuestro repositorio, usamos el *lag* ``-d``:

.. code:: shell

    $ git tag -d v1.4-lw
    Deleted tag 'v1.4-lw' (was e7d5add)

Esto **no borra la etiqueta de los repositorios remotos**. Hay dos formas de borrar las etiquetas en un servidor remoto. La primera es
``git push <remote> :refs/tags/<tagname>``:

.. code:: shell

    $ git push origin :refs/tags/v1.4-lw
    To /git@github.com:schacon/simplegit.git
    - [deleted]         v1.4-lw

La forma de interpretar esta orden es considerar que el valor nulo
antes de los dos puntos se envía a la etiqueta en el servidor remote, con
el efecto de que se borre la etiqueta.

No obstante, la forma más sencilla e intuitiva de borrar un *tag* remoto
es:

.. code:: shell

    $ git push origin --delete <tagname>

Source: `Git Basics -
Tagging <https://git-scm.com/book/en/v2/Git-Basics-Tagging>`__

Cómo ver un fichero tal y como está en otra rama
------------------------------------------------------------------------

Git puede mostrar la versión de un fichero que está en otra rama, sin
necesidad de cambiar a esa rama, usando el comando ``show``. Se le pasa
como parámetro el nonbre de la rama, dos puntos y la ruta del fichero:

.. code:: shell

    git show main:src/program.py

También podemos especificar un *commit* o referencia, en vez del nombre
de la rama. El siguiente ejemplo muestra la versión del fichero en el
*commit* anterior:

.. code:: shell

    git show HEAD~1:src/program.py

-  Fuente: `7 tips for improving your productivity with Git - DEV
Community <https://dev.to/dgenezini/7-tips-for-improving-your-productivity-with-git-ajg>`__

Cual es la diferencia entre un repositorio *bare* y otro normal
---------------------------------------------------------------

Cuando clonamos o creamos un proyecto, Git normalmente crea un
directorio de primer nivel para los ficheros del proyecto en si, y los
ficheros de administración del repositorio se ponen en otra carpeta,
dentro de la principal, normalmente llamada ``.git``. Tenemos tanto el
repositorio como el árbol de trabajo, es decir, una copia de todas las
carpetas y ficheros del proyecto.

Si creamos una repositorio *bare*, ya sea con ``git init --bare`` o
``git clone --bare``, el directorio que se crea es directamente el
directorio del repositorio, es decir, no se crea el directorio donde
normalmente se generan los ficheros del proyecto. Usar ``--bare``
incluye implícitamente la opción ``--no-checkout``, ya que no existe
directorio alguno donde desplegar el árbol de trabajo del proyecto.
Además, las ramas del repositorio remoto se crean como ramas locales
equivalentes, vinculadas directamente con las ramas remotas.

La distinción entre estos dos tipos de repositorios es un poco
inconsistente, y puede llevar a confusión, ya que el árbol de trabajo
del proyecto no tienen que incluir obligatoriamente el repositorio, y un
repositorio no tiene que incluir obligatoriamente una árbol de trabajo
de los ficheros del proyecto.

La variable de entorno ``$GIT_DIR`` enlaza el árbol de trabajo con el
repositorio que lo originó. Normalmente no tiene valor, y en este caso
Git busca en el directorio actual una carpeta llamada ``.git``. Si no lo
encuentra, va subiendo por el árbol de trabajo hasta que lo encuentre o
hasta que llegue al directorio ``$HOME`` del usuario. Sin embargo, en el
caso de usar un repositorio *bare*, lo más probable es que tengamos que
definir esta variable de entorno para indicar donde está el repositorio.

Fuentes:

-  `Git - git clone
documentation <https://git-scm.com/docs/git-clone>`__
-  `Stack Overflow - What’s the practical difference between a Bare and
non-Bare
repository? <https://stackoverflow.com/questions/5540883/whats-the-practical-difference-between-a-bare-and-non-bare-repository>`__

¿Cómo copio una versión de un fichero de una rama de git a otra?
----------------------------------------------------------------

Debes hacer:

.. code:: shell

    git checkout mi_otra_rama fichero.txt

Donde ``mi_otra_rama`` es la rama de donde quieres traer el fichero
``fichero.txt``.

Otras posbilidades:

.. code:: shell

    git checkout <commit_hash> <ruta_relativa_al_fichero_o_directorio>
    git checkout <remote_name>/<branch_name> <fichero_o_directorio>

Algunas notas:

-  Usando el *commit_hash* puedes traer ficheros de cualquier *commit*.

-  Funciona tanto para ficheros como para directorios.

-  se sobrescribirá el fichero ``fichero.txt``.

-  No funcionan los *wildcards*, pero sí las rutas relativas.

-  Puedes indicar múltiples rutas.

Otra alternativa:

.. code:: shell

    git show commit_id:path/to/file > path/to/file

Fuente: `Stack Overflow en
español <https://es.stackoverflow.com/questions/243064/cdocs/notes-on-git.mdC3docs/notes-on-git.mdB3mo-copio-una-versidocs/notes-on-git.mdC3docs/notes-on-git.mdB3n-de-un-fichero-de-una-rama-de-git-a-otra>`__


Cómo crear alias para los subcomandos de Git
------------------------------------------------------------------------

Usando ``git config`` podemos almacenar alias, en el ámbito que deseemos.
Para definir en el ámbito global, usamos el *flag* ``--global``. Estos
son los alias que suelo usar:

.. code:: shell

    git config --global alias.co checkout
    git config --global alias.sw switch
    git config --global alias.st status

Fuente: `Git - Git
Aliases <https://git-scm.com/book/en/v2/Git-Basics-Git-Aliases>`__

.. _what-is-head:

¿Cuál es el significado de ``HEAD``?
------------------------------------------------------------------------

El ``HEAD`` es simplemente una referencia al *commit* actual (normalmente,
el último) en la rama actual. **Solo puede haber un** ``HEAD`` **en un
momento dado** (Excluyendo ``git worktree``).  El contenido de ``HEAD`` se
almacena en ``.git/HEAD`` y consiste en los 40 bytes del *hash* del
*commit*.


¿Cómo retroceder HEAD a un *commit* anterior?
------------------------------------------------------------------------

- ¿Que significa *detached HEAD*? Que ``HEAD`` no está apuntando al último
  ``commit``, sino a uno anterior en la historia.

Si queremos configurar **a lo bruto** ``HEAD`` para que apunte a un
``commit`` específico:

.. code:: shell

    git reset --hard <hash>


Referencias e información adicional
------------------------------------------------------------------------

- Real Python - `Introduction to Git and GitHub for Python Developers`_

- `Five useful tips for a better commit message`_

- `Git tutorial`_

  Este tutorial incluye una breve referencia de todos los comandos
  disponibles en git. Resulta conveniente tenerlo a mano para revisar de
  forma rápida la forma de uso y opciones de cada orden.

- `Introduction to Version Control – Git and GitHub`_

- Julio Evans - `Oh shit, git!`_

- `Learn Git branching`_

- `OH my git! An open source game about learning Git`_

- `Pro Git`_: Este libro, disponible en papel y en la web, cubre todos los
  aspectos fundamentales de como funciona git y de como usarlo.


.. _`Oh shit, git!`: https://wizardzines.com/zines/oh-shit-git/
.. _Five useful tips for a better commit message: https://robots.thoughtbot.com/5-useful-tips-for-a-better-commit-message
.. _Git tutorial: https://git-scm.com/docs/gittutorial
.. _Introduction to Git and GitHub for Python Developers: https://realpython.com/python-git-github-intro/
.. _Introduction to Version Control – Git and GitHub: https://learningnetwork.cisco.com/s/article/introduction-to-version-control-git-and-github
.. _Learn Git branching: https://learngitbranching.js.org/
.. _OH my git! An open source game about learning Git: https://ohmygit.org/
.. _Especificando revisiones: http://www.kernel.org/pub/software/scm/git/docs/git-rev-parse.html#_specifying_revisions
.. _Pro Git: https://git-scm.com/book/en/v2
