WAF (*Web Application Firewall*)
========================================================================

.. tags:: linux, os, windows, seguridad, docker
   
.. contents:: Relación de contenidos
    :depth: 2

Qué es un :index:`WAF`
------------------------------------------------------------------------

Un **WAF** (*Web Application Firewall*, o cortafuegos de aplicaciones
web) es un software que brinda protección adicional a una aplicación web
o servidor web en funcionamiento frente a posibles ataques cuando estos
se conectan a Internet. Como su nombre sugiere, su funcionamiento es
similar al de un cortafuegos (*firewall*) a nivel de sistema, con la
diferencia de que el WAF protege únicamente la aplicación web, en lugar
de todas las conexiones del sistema.

Los WAF son útiles para proteger frente a técnicas de ataque HTTP
comunes, tales como inyecciones SQL, ataques de *scripts* entre sitios
(*cross-site scripting* o XSS) y ataques CSRF. Asimismo, pueden ofrecer
defensa contra ataques distribuidos de denegación de servicio (DDoS).

En lugar de que los usuarios se conecten directamente a la aplicación
web, el WAF se sitúa entre el usuario y dicha aplicación, filtrando las
solicitudes según la configuración y los ajustes establecidos. De este
modo, se permanece protegido frente a posibles amenazas.


Sistemas WAF de software libre
--------------------------------------------------------------------------

Open-appsec
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Openappsec** es un motor de seguridad basado en aprendizaje automático
(*machine learning*), diseñado para prevenir amenazas contra
aplicaciones web y API. Desarrollado principalmente en C++, utiliza
modelos de inteligencia artificial tanto supervisados como no
supervisados para la detección de amenazas, centrándose en prevenir las
vulnerabilidades incluidas en el «OWASP Top-10», así como ataques de día
cero. El software puede integrarse con Kubernetes Ingress, NGINX,
puertas de enlace de API (*API Gateways*) y otros sistemas. Su
funcionalidad principal consiste en analizar las solicitudes HTTP,
decodificando todas las partes de sus cargas útiles (*payloads*)
—incluyendo secciones en formato JSON o XML— y aplicando, al mismo
tiempo, medidas de control de acceso a nivel de dirección IP.

El sistema opera mediante dos modelos: primero, emplea un modelo
supervisado entrenado a nivel global que evalúa diversas variables
extraídas de cada solicitud HTTP, tales como indicadores de ataque o
agentes de usuario (user agents); a continuación, utiliza un modelo no
supervisado específico para el entorno, el cual analiza los patrones de
tráfico en tiempo real propios de la configuración de despliegue
particular, realizando un análisis más profundo si fuera necesario.

Este enfoque de doble capa garantiza una alta precisión a la hora de
distinguir entre actividades legítimas y maliciosas dentro de los flujos
de tráfico de red. No obstante, debido a las funciones de inteligencia
artificial que incorpora, puede resultar exigente en cuanto al consumo
de recursos; por ello, se recomienda proceder con precaución. 

Licencia de software: Apache 2.0. 
Lenguaje de programación: C++.

https://github.com/openappsec/openappsec

ModSecurity
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**ModSecurity** es un WAF de código abierto y multiplataforma,
compatible con los servidores web Apache, IIS y Nginx. Cuenta con un
robusto motor basado en eventos que ofrece protección frente a diversos
ataques a aplicaciones web, al tiempo que permite la monitorización, el
registro y el análisis en tiempo real del tráfico HTTP. En su versión
más reciente (v3), el software ha experimentado cambios arquitectónicos
significativos para eliminar su dependencia del servidor Apache, lo que
se traduce en un mejor rendimiento en distintas plataformas.

Desarrollado principalmente en C++ y conforme a los estándares C++17,
ModSecurity emplea diversas bibliotecas para realizar sus funciones. Una
de sus principales ventajas es su diseño modular, que facilita la
integración con plataformas como Nginx o IIS; dichas integraciones se
mantienen de forma independiente al núcleo del software, denominado
«Libmodsecurity». En otras palabras, este WAF puede integrarse en
cualquiera de los servidores web mencionados o en cualquier otro
software compatible.

Licencia de software: Apache-2.0
Lenguaje de programación: C++.

https://github.com/owasp-modsecurity/ModSecurity

BunkerWeb
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**BunkerWeb** utiliza NGINX como núcleo dentro de un contenedor Docker,
lo que le permite integrarse de forma fluida en diversos entornos, como
Linux, Docker, Swarm, Kubernetes y Microsoft Azure. El software ofrece
una amplia gama de funciones de seguridad, incluyendo soporte para HTTPS
con automatización mediante *Let’s Encrypt*, cabeceras de seguridad HTTP
para prevenir fugas de datos y el refuerzo (*hardening*) de TLS. Además,
incorpora el WAF ModSecurity junto con el conjunto de reglas base de
OWASP (*OWASP Core Rule Set*) para brindar una mayor protección frente a
amenazas comunes.

Un aspecto clave que distingue a BunkerWeb es su alto nivel de
personalización, posible gracias a una serie de configuraciones y
complementos (*plugins*) que pueden gestionarse a través de una interfaz
web intuitiva. Los usuarios pueden acceder a funcionalidades extensibles
e instalar complementos —como el antivirus ClamAV, entre otros—
disponibles en su repositorio oficial.

Los usuarios pueden optar por alojar el software por su cuenta
(self-hosting) o utilizar su servicio en la nube, denominado «BunkerWeb
Cloud» —similar a Cloudflare WAF—, diseñado para bloquear posibles
amenazas. Esta última opción, naturalmente, tiene un coste. 

Licencia de software: AGPL-3.0. 
Lenguaje de programación: Python.

https://github.com/bunkerity/bunkerweb

Coraza
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**OWASP Coraza** es un WAF de alto rendimiento y código abierto, desarrollado
en Go. Es compatible con los conjuntos de reglas SecLang de ModSecurity
y con el *OWASP Core Rule Set v4*, lo que permite proteger las
aplicaciones frente a una amplia gama de ataques, tales como inyección
SQL (SQLi), *Cross-Site Scripting* (XSS), inyección de código PHP y Java,
HTTPoxy y Shellshock, entre otros. El software ofrece capacidad de
extensión mediante diversas integraciones para implementaciones en
entornos locales (*on-premise*) y permite a los usuarios crear
funcionalidades personalizadas a través de sistemas de registro de
auditoría o motores de persistencia.

Entre sus características principales destaca su capacidad para
sustituir directamente al motor ModSecurity de Trustwave, manteniendo al
mismo tiempo los estándares de seguridad de la industria y generando un
número mínimo de falsas alarmas.

Licencia de software: Apache-2.0. 
Lenguaje de programación: Go.

https://github.com/corazawaf/coraza
