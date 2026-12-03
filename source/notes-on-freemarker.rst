Apache FreeMarker
========================================================================

.. tags:: web, development, apache, java

.. index:: pair Apache; FreeMarker

¿Qué es Apache FreeMarker?
------------------------------------------------------------------------

**Apache FreeMarker** es un motor de plantillas: una biblioteca de Java
diseñada para generar resultados en formato de texto (páginas web HTML,
correos electrónicos, archivos de configuración, código fuente, etc.) a
partir de plantillas y datos dinámicos. Las plantillas se escriben en el
lenguaje de plantillas de FreeMarker (*FreeMarker Template Language*,
FTL), un lenguaje sencillo y especializado (a diferencia de un lenguaje
de programación completo, como PHP).

Por lo general, se utiliza un lenguaje de programación de propósito
general (como Java) para preparar los datos (realizar consultas a bases
de datos, efectuar cálculos de negocio, etc.) y posteriormente,
FreeMarker presenta dichos datos utilizando plantillas. En la plantilla,
el enfoque reside en cómo presentar la información, mientras que, fuera
de ella, el enfoque se centra en qué datos presentar.

.. figure:: freemarker/overview.png
   :alt: Esquema de uso de FreeMarker

Este enfoque se conoce comúnmente como el patrón MVC
(*Model-View-Controller*) o MVT (*Model-View-Template*) y es
especialmente popular en el desarrollo de páginas web dinámicas.
Facilita la separación de roles entre los diseñadores de páginas web
(autores de HTML/CSS) y los desarrolladores (habitualmente programadores).
De este modo, los diseñadores no tienen que enfrentarse a una lógica
compleja dentro de las plantillas y pueden modificar la apariencia de
una página sin necesidad de que los programadores alteren o recompilen
el código.

Aunque FreeMarker se creó originalmente para generar páginas HTML dentro
de frameworks de aplicaciones web, no está limitado a *servlets*, HTML,
ni a ningún entorno web específico; también se utiliza en aplicaciones
que no son de carácter web.

Características de Apache FreeMarker
------------------------------------------------------------------------

- **Lenguaje de plantillas potente**: incluye bloques condicionales,
  iteraciones, asignaciones, operaciones y formateo de cadenas y valores
  aritméticos, macros y funciones, capacidad para incluir otras
  plantillas, escape de caracteres por defecto (opcional), entre muchas
  otras funcionalidades.

- **Versátil y ligero**: sin dependencias externas, capaz de generar
  cualquier formato de salida, permite cargar plantillas desde diversas
  fuentes (mediante un sistema modular) y ofrece múltiples opciones de
  configuración.

- **Soporte para internacionalización y localización**: formateo de
  números, fechas y horas según la configuración regional (*locale*),
  además de la posibilidad de utilizar variantes de plantillas adaptadas
  a diferentes idiomas o regiones. 

- **Capacidades de procesamiento XML**: permite integrar estructuras DOM
  XML en el modelo de datos para recorrerlas o incluso procesarlas de
  manera declarativa.

- **Modelo de datos flexible**: los objetos Java se exponen a la
  plantilla como un árbol de variables a través de adaptadores
  modulares, los cuales determinan cómo son percibidos dichos objetos
  desde la plantilla.

- **Licencia Apache**: FreeMarker es software libre, distribuido bajo la
  Licencia Apache, versión 2.0 [1]_ . 

.. [1] El proyecto es propiedad de la Apache Software Foundation desde
   la versión 2.3.24-pre01 (2 de septiembre de 2015). Las versiones
   anteriores tienen un titular de derechos de autor distinto.
