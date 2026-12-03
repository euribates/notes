Nginx
========================================================================

.. tags:: web, devops


Nginx
-----

**Nginx** es un servidor web/proxy inverso ligero de alto rendimiento y
un proxy para protocolos de correo electrónico. Es software libre y de
código abierto, licenciado bajo la Licencia BSD simplificada; también
existe una versión comercial distribuida bajo el nombre de Nginx Plus.

Increase Request Timeout in NGINX
------------------------------------------------------------------------

For example, you want to increase request timeout to 300 seconds. Then
you need to add ``proxy_read_timeout``, ``proxy_connect_timeout``,
``proxy_send_timeout`` directives to http or server block. Here the http
block allows the changes in all server in NGINX.

To make changes for all servers, edit the NGINX main configuration file
and add the following content under ``http`` block.

.. code::

    http {
        ...
        proxy_read_timeout 300;
        proxy_connect_timeout 300;
        proxy_send_timeout 300;
        ...
    }

In case, you just want to increase request timeout for a specific server
or subdomain, then add the directives for its server block only. Edit
the specific server block configuration file and add the following
settings:

.. code::

    server{
        ...
        proxy_read_timeout 300;
        proxy_connect_timeout 300;
        proxy_send_timeout 300;
        ...
    }

After making the changes, you must restart the NGINX service to apply
changes:

.. code:: shell

    sudo systemctl restart nginx

Fuente: `How to Increase Request Timeout in NGINX – TecAdmin <https://tecadmin.net/increase-request-timeout-in-nginx/>`_


Cómo comprobar si el fichero de configuración de nginx es correcto
------------------------------------------------------------------------

Se puede ejecutar:

.. code:: shell

    nginx -t


Cómo saber que version de nginx tengo instalada
------------------------------------------------------------------------

Desde la línea de comandos:

.. code:: shell

    nginx -v


Como instalar php con nginx
------------------------------------------------------------------------

Suponemos instalado nginx, si no:

.. code:: shell

    sudo apt-get install nginx -y
    sudo systemctl start nginx
    sudo systemctl enable nginx

Instalamos PHP 7.4:

.. code:: shell

    sudo apt-get install php7.4 -y
    php --version

Debería devolver:

.. code::

    PHP 7.4.3-4ubuntu2.19 (cli) (built: Jun 27 2023 15:49:59) ( NTS )
    Copyright (c) The PHP Group
    Zend Engine v3.4.0, Copyright (c) Zend Technologies
    with Zend OPcache v7.4.3-4ubuntu2.19, Copyright (c), by Zend Technologies

Instalar PHP7.4-FPM y otras extensiones
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Nginx no procesa directamente PHP, es necesario instalar PHP-FPM, que es
una alternativa PHP a FastCGI, con algunas funcionmalidades adicionales
para sitios con mucha carga.

.. code:: shell

    sudo apt install php7.4-fpm php7.4-cli php7.4-mysql php7.4-curl php7.4-json -y

Y si todo ha ido bien, lo activamos:

.. code:: shell

    sudo systemctl start php7.4-fpm
    sudo systemctl enable php7.4-fpm

Fuente: | `How to install PHP 7.4 With Nginx on Ubuntu 20.04 - RoseHosting <https://www.rosehosting.com/blog/how-to-install-php-7-4-with-nginx-on-ubuntu-20-04/>`_

Como configurar Nginx junto con *Let's Encrypt* para servir HTTPS
------------------------------------------------------------------------

Primero hay que instalar el programa ``certbot`` de *Let's Encrypt*.
Afortunadamente, esto es muy fácil con Linux:

.. code:: bash

    $ apt install certbot

Solicitar los certtificados por primera vez con certbot

.. code:: bash

    $ sudo certbot --nginx -d pythoncanarias.es -d www.pythoncanarias.es

Si vamos a servir varios dominios con el mismo certificado, usamos el
*flag* ``-d`` las veces que haga falta.

Podemos comprobar la validez de los certificados y las fechas de validez
con:

.. code:: bash

    sudo openssl x509 -in /etc/letsencrypt/live/beta.pythoncanarias.es/fullchain.pem \
         -noout -dates -subject -issue

Ahora tenemos que modificar el fichero de configuración de nginx como en
el siguiente ejemplo:

.. code::

    server {
        listen 443 ssl http2;
        server_name example.com www.example.com;

        ssl_certificate /etc/letsencrypt/live/example.com/fullchain.pem;
        ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;

        client_max_body_size 20M;

        location /static/ {
            alias /srv/myapp/staticfiles/;
        }

        location /media/ {
            alias /srv/myapp/media/;
        }

        location / {
            proxy_pass http://unix:/run/gunicorn-myapp.sock:;
            proxy_set_header Host $host;
            proxy_set_header X-Forwarded-Host $host;
            proxy_set_header X-Forwarded-Port $server_port;
            proxy_set_header X-Forwarded-Proto $scheme;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_redirect off;
        }
    }
    
Cómo tener varios certificados por servidor con Let's encrypt
------------------------------------------------------------------------

Se puede hacer sin ningún problema gracias a `SNI`_.

.. _SNI: https://en.m.wikipedia.org/wiki/Server_Name_Indication 


Cuál es la diferencia entre ``root`` y ``alias`` en Nginx
------------------------------------------------------------------------

Existe una diferencia importante entre las directivas ``root`` y
``alias``, y es en la forma en que se procesa la ruta especificada en
cada una de ellas.

- En el caso de ``root``: la parte correspondiente a ``location`` se
  **añade** a la ruta definida en ``root``:

    ruta final = `root` + `location`

- En el caso de usar ``alias``: la parte correspondiente a ``location``
  es **reemplazada** por la ruta definida en ``alias``

    ruta final = `alias`

Por ejemplo, supongamos que tenemos la siguiente configuración:

.. code::

    location /static/ {
        root /var/www/app/static/; 
        autoindex off;
        }

En este caso, la ruta final que determinará Nginx será:

.. code::

    /var/www/app/static/static

Esto devolverá un error 404 (A no ser que exista un directorio `static/`
dentro de `static/`, pero suponemos que no es esto lo que queremos).
Esto ocurre porque la parte `location` se añade a la ruta especificada
en `root`. Por lo tanto, al usar `root`, la forma correcta sería:

.. code::
    location /static/ {
        root /var/www/app/; 
        autoindex off;
        }

Por otro lado, con `alias`, la parte `location` se descarta. Así pues,
para la configuración:

.. code::

    location /static/ {
        alias /var/www/app/static/; 
        autoindex off; 
        }

Atención a esta barra diagonal final.

la ruta final se formará correctamente como:

.. code::

    /var/www/app/static

Por tanto, `alias` simplemente permite definir una nueva ruta que
representa una ruta «real» existente. La parte `location` constituye esa
nueva ruta, por lo que es reemplazada por la ruta real. Funciona
como un enlace simbólico en Unix/Linux.

`root`, en cambio, no es una ruta nueva; contiene información que debe
combinarse con otros datos para obtener la ruta final. Por consiguiente,
la parte `location` se utiliza, en lugar de descartarse.

Fuente:

- https://stackoverflow.com/questions/10631933/
