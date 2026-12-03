MQTT
========================================================================

.. tags:: protocol,network,IoT,mqtt

.. contents:: Relación de contenidos
    :depth: 2

.. index:: single: MQTT

Qué es MQTT?
-----------------------------------------------------------------------

**MQTT** es un protocolo de tipo *publish/subscribe* (también llamado
*Observer*) diseñado para interconectar dispositivos *IoT* (*Internet of
Things*).

Al contrario que los protocolos de tipo solicitud/respuesta,
como puede ser por ejemplo HTTP, MQTT opera mediante un mecanismo de
eventos, permitiendo enviar (*push*) mensajes a los clientes. Esta
aproximación permite implementar soluciones muy eficientes y altamente
escalables, desacoplando a los productores de datos de los consumidores
de datos y, por tanto, evitando las dependencias entre ellos.

Opera sobre TCP/IP y su *overhead* es mínimo: la cabecera fija tiene
solo 2 bytes, lo que lo hace ideal para redes celulares (LTE/4G),
conexiones por satélite o enlaces serie.

Los dos componentes esenciales para poder establecer una comunicación
con MQTT son los clientes MQTT y un *broker* o intermediario de
mensajes, como se muestra en el siguiente diagrama:

.. figure:: mqtt/mqtt-model.jpg
   :alt: Modelo Publicación/Subscripcion de MQTT

.. todo:: Incluir en estas notas todo lo que hay
   en los apuntes del Cabildo sobre MQTT, especialmente
   los gráficos.

Algunos aspectos importantes de MQTT
-----------------------------------------------------------------------

- Los mensajes **no se envían a los clientes**.

- Los mensajes son **publicados** en el *broker*, bajo una determinada
  etiqueta o *topic*.

- El *broker* debe encargarse de filtrar los mensajes basándose en el
  *topic*, y en base a esto, **enviarselos** a los suscriptores.

- Un cliente solo recibirá los mensajes enviadoos bajo un determinado
  *topic* si y solo si previamente el cliente se ha **suscrito** al
  *topic*.

- **No hay ninguna conexión directa** entre *publishers* y *subscribers*.

- **Todos** los clientes puede publicar y/o suscribirse.

- Los *brokers* de MQTT **normalmente no almacenan** los mensajes.


Cómo funciona MQTT
-----------------------------------------------------------------------

MQTT utiliza TCP/IP para conectarse al broker.  Una vez establecida una
conexión, se puede hablar a través de ella hasta que una de las partes
cuelgue. La mayoría de los clientes MQTT se conectarán al *broker* y
permanecerán conectados incluso si no envían datos. El broker confirma las
conexiones mediante un mensaje de confirmación de conexión. No se puede
publicar ni suscribirse a menos que se esté conectado.

.. figure:: mqtt/mqtt-protocol.jpg
    :alt: Protocolo de conexión de MQTT

Protocolo de conexión de MQTT
------------------------------------------------------------------------

Todos los clientes deben tener un nombre o ID de cliente. El *broker*
utiliza el nombre del cliente para realizar el seguimiento de las
suscripciones, etc. Los nombres de los clientes deben ser únicos. Si
intenta conectarse a un *broker* con el mismo nombre que un cliente
existente, la conexión con el cliente existente se interrumpe.

Dado que la mayoría de los clientes MQTT intentan reconectarse tras una
desconexión, esto puede generar un bucle de desconexiones y conexiones.

La siguiente captura de pantalla muestra lo que sucede cuando intento
conectar un cliente al *broker* con el mismo ID de cliente que un
cliente existente.

.. figure:: mqtt/mqtt-trace.jpg
    :alt: Errores de conexión


Sesiones limpias frente a sesiones no limpias
-----------------------------------------------------------------------

Los clientes MQTT establecen por defecto una **sesión limpia** con un
*broker*. Una sesión limpia es aquella en la que no se espera que el
*broker* recuerde nada sobre el cliente al desconectarse.

Con una **sesión no limpia**, el *broker* recordará las suscripciones
del cliente y podría retener mensajes no entregados. Sin embargo, esto
depende de la calidad del servicio utilizada al suscribirse a los
temas y de la calidad del servicio utilizada al publicar en ellos.

Last Will Messages
-----------------------------------------------------------------------

La idea del **mensaje de testamento** es notificar a un suscriptor
que el editor no está disponible debido a una interrupción de la red. El
cliente editor lo establece y se configura por tema, lo que significa que
cada tema puede tener su propio mensaje de último testamento.

El mensaje se almacena en el intermediario y se envía a cualquier cliente
suscriptor (a ese tema) si falla la conexión con el editor.

Si el editor se desconecta normalmente, el mensaje de testamento no
se envía.

El mensaje  de testamento se incluye con el mensaje de solicitud de
conexión.

Fuentes:

- `Steve’s Guide to Networking, IoT and the MQTT Protocol <http://www.steves-internet-guide.com/>`_

Calidad de servicio con MQTT
------------------------------------------------------------------------

MQTT define diferentes calidades de servicios, que se pueden resumir en
la siguiente tabla:

+-------+---------------+---------------------------+------------------+
| Nivel | Nombre        | Garantía                  | Uso típico       |
+=======+===============+===========================+==================+
| QoS 0 | At most once  | Sin confirmación, puede   | Telemetría no    |
|       |               | perderse.                 | crítica          |
+-------+---------------+---------------------------+------------------+
| QoS 1 | At least once | Confirmado, puede         | Alarmas, eventos |
|       |               | duplicarse                |                  |
+-------+---------------+---------------------------+------------------+
| QoS 2 | Exactly once  | Entrega exacta, mayor     | Transacciones    |
|       |               | sobrecarga                | críticas         |
+-------+---------------+---------------------------+------------------+

Las opciones de ``Retain`` y ``Clean Session``
------------------------------------------------------------------------

- *Retain flag*: el bróker almacena el último mensaje de un *topic*. Un
  nuevo suscriptor lo recibe inmediatamente al conectarse.

- *Clean Session = false*: el bróker persiste las suscripciones y
  mensajes de nivel de calidad QoS 1/2 pendientes entre reconexiones.
  Esencial para dispositivos móviles o con conectividad intermitente.

- *Last Will and Testament* (LWT): mensaje que el bróker publica
  automáticamente si el cliente se desconecta de forma inesperada.

Ejemplos de Código Python de un Publisher básico con ``paho-mqtt``:

.. code:: python

    import paho.mqtt.client as mqtt
    import json
    import time

    BROKER = "broker.hivemq.com"
    PORT = 1883
    TOPIC = "factory/line1/temperature"

    client = mqtt.Client(client_id="teltonika-rut955-01", clean_session=False)
    client.username_pw_set("user", "password")

    # Last Will Testament: notifica desconexión inesperada
    client.will_set(
        topic="factory/line1/status",
        payload=json.dumps({"status": "offline", "device": "RUT955-01"}),
        qos=1,
        retain=True
    )

    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    payload = json.dumps({
        "device_id": "RUT955-01",
        "timestamp": int(time.time()),
        "temperature": 72.4,
        "unit": "celsius",
        "location": "factory/line1"
        })

    # Publicar con QoS 1 y retain=True
    result = client.publish(topic=TOPIC, payload=payload, qos=1, retain=True)
    result.wait_for_publish()
    print(f"[OK] Publicado en {TOPIC}: {json.dumps(payload, indent=2)}")

    client.loop_stop()
    client.disconnect()

Ejemplo de *Subscriber* con *callback* y comodines:

.. code:: python

    import paho.mqtt.client as mqtt
    import json

    def on_connect(client, userdata, flags, rc):
        codes = {0: "Conectado", 1: "Versión incorrecta", 5: "No autorizado"}
        print(f"Conexión: {codes.get(rc, f'Error {rc}')}")
        # Suscribirse a todos los sensores de la fábrica
        client.subscribe("factory/#", qos=1)

    def on_message(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            print(f"[{msg.topic}] QoS={msg.qos} Retain={msg.retain}")
            print(f"  device_id : {data.get('device_id')}")
            print(f"  timestamp : {data.get('timestamp')}")
            print(f"  value     : {data.get('temperature')} {data.get('unit','')}")
        except json.JSONDecodeError:
            print(f"Payload no JSON: {msg.payload}")

    client = mqtt.Client(client_id="dashboard-subscriber-01", clean_session=False)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect("broker.hivemq.com", 1883, keepalive=60)
    client.loop_forever()  # Bloquea y procesa mensajes indefinidamente


Buenas Prácticas y Consideraciones de Seguridad con MQTT
------------------------------------------------------------------------

- Usar un esquema seguro de **Autenticación**: usa siempre
  usuario/contraseña o certificados X.509. Nunca dejar el bróker sin
  autenticación en producción.

- Usar TLS obligatorio: Usar el puerto 8883 para conexiones cifradas. El
  puerto 1883 (sin TLS) solo debería usarse en un entorno de redes
  aisladas.

- Uso de una jerarquía consistente en el **Diseño de topics**: usar
  jerarquías claras, como por ejemplo
  ``{organización}/{sitio}/{dispositivo}/{tipo_dato}``. Evita definir
  *topics* genéricos como ``data`` o ``sensor``.

- Usar el nivel adecuado de **calidad del servicio**: no usar ``QoS 2``
  por defecto; la sobrecarga de 4 mensajes por publicación puede saturar
  redes lentas.

- Definir listas de control de acceso (*Access Control List* - ACLs) en
  el bróker: esto nos permite restringir qué clientes pueden
  publicar/suscribirse a qué *topics*. Un sensor no debería poder
  suscribirse a comandos de otros dispositivos.

- Usar la **monitorización**: suscribirse a ``$SYS/#`` en *Mosquitto*,
  por ejemplo, para acceder a las métricas del bróker: conexiones
  activas, mensajes/segundo, bytes transferidos, etc.


Implementaciones gratuitas de MQTT
------------------------------------------------------------------------

Hay varias implementaciones libres/gratuitas:

.. index:: pair: Mosquito; Apache

Apache Mosquitto
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Eclipse Mosquitto** es un intermediario de mensajes (*message broker*)
de código abierto —con licencias EPL/EDL— que implementa el protocolo
MQTT en sus versiones 5.0, 3.1.1 y 3.1. Mosquitto es ligero y resulta
adecuado para su uso en todo tipo de dispositivos, desde computadoras de
placa única de bajo consumo hasta servidores completos.

El proyecto Mosquitto también proporciona una biblioteca en lenguaje C
para implementar clientes MQTT, así como las herramientas de línea de
comandos `mosquitto_pub` y `mosquitto_sub`.

- https://mosquitto.org/

.. index:: single: VerneMQ

VerneMQ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**VerneMQ** es un bróker MQTT distribuido de alto rendimiento. Se escala
horizontal y verticalmente en hardware convencional para admitir un gran
número de publicadores y consumidores simultáneos, manteniendo al mismo
tiempo una baja latencia y tolerancia a fallos.

- https://vernemq.com/

.. index:: single: HiveMQ

HiveMQ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La plataforma **HiveMQ** integra el flujo de datos, la inteligencia de
datos y los agentes de IA en una única aplicación. Utilice esta
plataforma para implementar, supervisar y gestionar toda su red IoT,
desde un bróker central hasta los dispositivos en el extremo (*edge*).

- https://www.hivemq.com/

MQTTBox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Herramienta de asistencia para desarrolladores, diseñada para crear y
probar el protocolo de conectividad MQTT.

- https://github.com/workswithweb/MQTTBox
