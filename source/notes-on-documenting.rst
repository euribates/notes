Notas sobre documentación
========================================================================

.. tags:: documentation, learning

.. contents:: Relación de contenidos
    :depth: 2

Usar un WiKi para aprendizaje, notas y guardar enlaces interesantes
--------------------------------------------------------------------------

I’ve been extending and improving my personal wiki for 1 year now and it
has been one of the best things I’ve done. I found writing blog posts
was too high friction and very often didn’t finish things because there
is so much you can talk about in any given article. But a wiki is just a
living document containing your notes and thoughts on things. I also use
it as my public bookmark manager as I collect interesting to me links
under each topic.

For my wiki, I render everything to the web first with
`GitBook <https://www.gitbook.com/>`__. And I have a macro I run that
automatically commits any changes I’ve made with Sublime Text on the mac
and Ulysses on the phone so everything is super easy to edit and
publish.


El modelo C4
--------------------------------------------------------------------------

El **modelo C4** es un enfoque de diagramación de arquitectura de
software que prioriza la abstracción, basándose en abstracciones que
reflejan la forma en que los arquitectos y desarrolladores de software
conciben y construyen el software. El conjunto reducido de abstracciones
y tipos de diagramas hace que el modelo C4 sea fácil de aprender y
utilizar.

Fuente: `The C4 model for visualising software architecture <https://c4model.com/>`__.

Cómo documentar la infraestrutura
------------------------------------------------------------------------

Debemos empezar con un **resumen de alto nivel** donde se explique lo
que hace el sistema, y también lo que debería hacer. La segunda parte
deba explicar los detalles del problema que se está intentando
solucionar, los desafíos que suponen, y las suposiciones realizadas. El
objetivo de la sección es que el lector entienda «el porqué».

A continuación iríamos describiendo todos los **componentes de alto
nivel**: Aquí he usado esta base de datos relacional par cubrir el
requerimiento xyz, aquí usamos un *firewall* con los puertos xyx, para
este otro requerimiento, usamos xyz para el :term:`DNS`, etc.

Después vendría los **detalles de nivel inferior**: Esquemas de la base
de datos, tamaños de registro, estimación de capacidades, descubrimiento
de servicios, estrategias de recuperación ante fallos, etc.

Si hace falta, una sección de **configuración**, donde se debe
especificar detalles especiales o que puedan resultar confusos acerca de
la configuración.

A continuación, una sección de **operaciones**, con todas las
operaciones habituales que se pueden / deben realizar en el sistema.
Como parar y arrancar servicios, como inspeccionar los *logs*, como
escalar el sistema, como se despliegan los cambios, etc.

Por último, suelo incluir algunos resultados de las pruebas que pueden
ser relevantes: Cuantas operaciones de escritura por minuto puede
soportar, cuanto tiempo lleva la recuperación desde una caida total,
cuantas cosas podemos hacer en un periodo de tiempo X, etc.

Tengo una plantilla que he ido desarrollando a lo largo de los años;
simplemente la abro, empiezo a completar las secciones y elimino lo que
no es relevante. La idea general es comenzar con un enfoque de alto
nivel e ir profundizando en los aspectos que requieren una mayor
descripción. No hace falta entrar en detalles sobre elementos comunes o
tecnologías bien conocidas; céntrate solo en lo que el público objetivo
necesite saber, teniendo siempre presente la siguiente pregunta: «¿Qué
detalles olvidaremos todos dentro de tres años, cuando tengamos que
arreglar esto?».

Y procurar siempre incluir todos los diagramas, imágenes y ejemplos que
se pueda.

Enlace a la plantilla: `Design Document Template`_

El sistema de documentación Diátaxis
------------------------------------------------------------------------

Fuente: https://diataxis.fr/


El sistema **Diátaxis** es un modelo mental y formal útil a la hora de
documentar un sistema informático. Lo hace identificando cuatro
necesidades diferentes que se deben cubrir, y que se corresponden con
cuatro tipos de documentación que ya conocemos:

-  Los **tutoriales**: Un tutorial es una **lección** que guía al
   estudiante **paso a paso** a través de una **experiencia de
   aprendizaje**. Un tutorial es siempre práctico: el usuario realiza
   una actividad bajo la orientación de un instructor. Está diseñado en
   torno a una situación que el estudiante puede comprender, y en la que
   el instructor es responsable de la seguridad y el éxito del alumno.
   El propósito es que el alumno gane a la vez conocimiento y confianza.
   Ejemplo: Una lección de aprender a conducir.

-  Las **guías prácticas** o *how-to*: Una guía práctica aborda un
   objetivo o problema del mundo real y da instrucciones concretas para
   ayudar al usuario que se encuentra en esa situación. Se dirigen
   siempre a un usuario que ya posee los conocimientos necesarios y del
   que se espera que sepa utilizar la guía para llevar a cabo su
   trabajo. A diferencia de un tutorial, el objetivo de una guía
   práctica es la realización de la tarea, más que en el aprendizaje.
   Ejemplo: Como configurar *docker* para desarrollo.

-  La **referencia técnica**: Las guías de referencia contienen una
   descripción técnica —los fríos datos— que un usuario necesita para
   realizar tareas correctamente: información **precisa, completa y
   fiable**, libre de distracciones o interpretaciones. Contienen
   conocimiento proposicional o teórico, no instrucciones paso a paso
   para la acción.

   Como en el caso anterior, está destinada al usuario que se encuentra
   realizando una tarea; este debe poseer la competencia necesaria para
   interpretarla y utilizarla correctamente. A diferencia del caso
   anterior, el material de referencia es **neutro**; no se centra en lo
   que el usuario está haciendo en un momento dado.

   Ejemplo: Una carta náutica. Puede ser utilizada por el navegante de
   un barco para trazar una ruta, pero también por un juez instructor.

-  El **texto descriptivo o explicativo**, de alto nivel. Aportan
   contexto y antecedentes. Explican y sitúan los temas en un panorama
   más amplio. La explicación conecta conceptos y ayuda a responder a
   las pregunta tipo «¿Por qué?». A menudo requiere abordar el tema
   desde distintas perspectivas; puede incluir opiniones y adoptar
   diversos puntos de vista. Su finalidad es apoyar el estudio del
   usuario —tal como hacen los tutoriales—, no su trabajo práctico.

   A menudo , los tutoriales sobrecargan las explicaciones con
   información que distraen y no aportan demasiado valor. Resulta más
   útil una explicación mínima («Aquí utilizamos HTTPS porque es más
   seguro») y proporcionar un enlace a un artículo detallado (por
   ejemplo, «Comunicación segura mediante cifrado HTTPS») para cuando el
   usuario esté preparado para profundizar en el tema.

El diagrama de Diátaxis agrupa estos tipos de documentación usando dos
ejes.

El primer eje mostraría un rango desde la documentación **útil a la hora
de aprender** frente a la documentación **útil a la hora de trabajar**.
Los tutoriales y el texto explicativo se agrupan en el primer caso, el
del estudio, mientras que las referencias y las guías *how-to* se
agrupan en el segundo.

El segundo eje va desde el conocimiento práctico al conocimiento
teórico. En este planteamiento, Los tutoriales y las guías *how-to* son
conocimiento práctico, mientras que las referencias y el texto
explicativo son conocimiento teórico.

De forma gráfica:

.. code::

                Útil al estudiar ←───────→ Útil al trabajar
             ┌────────────────────────┬───────────────────────┐
             │                        │                       │
    Teoría   │      Tutoriales        │ Guías *How-to*        │
        ↑    │                        │                       │
        │    ├────────────────────────┼───────────────────────┤
        ↓    │                        │                       │               
    Práctica │   Texto explicativo    │ Referencia técnica    │
             │                        │                       │
             └────────────────────────┴───────────────────────┘


Enlaces
--------------------------------------------------------------------------

- `Design Document Template`_

- `Does anyone else keep their own knowledge wiki?`_

- `How do you document your infrastructure`_

- `Richard Litt List of knowledge repositories`_

- `The Blue Book`_

- `The C4 model for visualising software architecture`_

.. _`Does anyone else keep their own knowledge wiki?`: https://lobste.rs/s/ord0rg/does_anyone_else_keep_their_own_knowledge
.. _How do you document your infrastructure: https://www.reddit.com/r/aws/comments/dxmkci/how_do_you_document_your_infrastructure/
.. _Richard Litt List of knowledge repositories: https://github.com/RichardLitt/meta-knowledge
.. _The Blue Book: https://lyz-code.github.io/blue-book/
.. _The C4 model for visualising software architecture: https://c4model.com/
.. _Design Document Template: https://docs.google.com/document/d/13_F8_nAIrYj3c_L9LVTMS7pZrP66O1fUAvRfonAE9Gk/edit?usp=sharing
