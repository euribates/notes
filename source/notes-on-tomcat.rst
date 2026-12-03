Apache Tomcat
========================================================================

.. tags:: web,development,java,network

.. contents:: Relación de contenidos
    :depth: 2

.. index:: pair: Tomcat; Apache

**Apache Tomcat** (también llamado **Jakarta Tomcat** o simplemente
**Tomcat**) funciona como un contenedor de *servlets* desarrollado bajo
el proyecto Jakarta en la Apache Software Foundation. Tomcat implementa
las especificaciones de los *servlets* y de *Java Server Pages* (JSP).
Es *software* libre, basado en :doc:`Java <notes-on-java.rst>`.

Tomcat **no** es un servidor de aplicaciones, como JBoss o JOnAS.
Incluye el compilador Jasper, que compila JSPs convirtiéndolas en
*servlets*. El motor de *servlets* de Tomcat a menudo se presenta en
combinación con el servidor web Apache.

Estructura de directorios de Apache Tomcat
------------------------------------------------------------------------

La jerarquía de directorios de instalación de Tomcat incluye:

- ``bin``: arranque, cierre, y otros scripts y ejecutables

- ``common``: clases comunes que pueden utilizar Catalina y las
  aplicaciones web

- ``conf``: ficheros XML y los correspondientes DTD para la
  configuración de Tomcat

- ``logs``: *logs* de Catalina y de las aplicaciones

- ``server``: clases utilizadas solamente por Catalina

- ``shared``: clases compartidas por todas las aplicaciones web

- ``temp```: Para ficheros y directorios temporales

- ``webapps``: directorio que contiene las aplicaciones web

- ``work``: almacenamiento temporal de ficheros y directorios

Las variables ``CATALINA_HOME`` y ``CATALINA_BASE``
------------------------------------------------------------------------

A lo largo de la documentación, se hace referencia a las dos propiedades
siguientes:

- ``CATALINA_HOME``: Representa la raíz de la instalación de Tomcat

- ``CATALINA_BASE``: Representa la raíz de la configuración en tiempo de
  ejecución de una instancia específica de Tomcat. Si desea tener varias
  instancias de Tomcat en una misma máquina, utilice la propiedad
  CATALINA_BASE.

Si se asignan ubicaciones distintas a estas propiedades, la ubicación de
``CATALINA_HOME`` contendrá los recursos estáticos, como archivos ``.jar`` o
archivos binarios. La ubicación de ``CATALINA_BASE`` contendrá los archivos
de configuración, los archivos de registro (logs), las aplicaciones
desplegadas y otros elementos necesarios para la ejecución.

Por defecto, ambas variables apuntan al mismo directorio.


