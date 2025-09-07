
# PFO1 - Chat Cliente/Servidor con Sockets y SQLite (Python)


**Materia:** Programación sobre redes  

**Alumno:** Juan Guillermo Oliver 

**Docente:** Alan Portillo  


Implementación de un chat básico **Cliente-Servidor** en Python que:

- Escucha conexiones TCP en `localhost:5000` (servidor).

- Recibe mensajes desde múltiples clientes (hilos).

- Guarda cada mensaje en **SQLite** con: `id, contenido, fecha_envio, ip_cliente`.

- Responde al cliente con `"Mensaje recibido: <timestamp>"`.


## Requisitos

- **Python 3.10+** (desde [python.org](https://www.python.org/downloads/)).


## Estructura del proyecto

pfo1-chat/

├─ server.py        # Servidor TCP + SQLite (multihilo)

├─ client.py        # Cliente TCP interactivo

├─ chat.db          # (se crea al ejecutar el servidor)

└─ README.md



## Paso a paso

1) **Clona el repositorio**  


2) **Abre la carpeta del repositorio o usa un editor de código como VSCode y luego abre una terminal**  

   _File_ → _Open Folder…_ → seleccioná la carpeta.


3) **Ejecutar el servidor**  

   En la terminal:

   ```git bash

   python server.py

   ```

   Verás: `[*] Servidor escuchando en 127.0.0.1:5000 ...`  


4) **Ejecutar el cliente**  

   Abrí **otra** terminal y ejecuta:

   ```git bash

   python client.py

   ```

   Escribí algunos mensajes. Para salir, tipeá `éxito` o `exito`.


5) **Verifica la base de datos**  

   El archivo `chat.db` se crea automáticamente.  

   Si querés ver los datos guardados sin instalar herramientas extra, corré el archivo chequear_db.py:

   > Alternativa visual: en VS Code podés instalar extensiones como **SQLite Viewer** o **SQLTools** (opcional).

## Decisiones de diseño

- **Multihilo por cliente:** cada conexión se atiende en un `thread` dedicado.

- **SQLite con `timeout`:** para evitar `database is locked` cuando hay escrituras concurrentes.

- **Codificación UTF-8:** el cliente y servidor usan UTF-8; se acepta `éxito` o `exito`.

- **SO_REUSEADDR:** facilita reiniciar el servidor sin esperar a TIME_WAIT.


## Errores comunes y soluciones

- `OSError: [WinError 10048] Only one usage of each socket address`  

  → Ya hay algo usando el puerto 5000. Cerrá el proceso anterior o cambiá el puerto en `iniciar_servidor()`.

- `database is locked`  

  → Reintentá; el código usa `timeout=10`. Evitá abrir `chat.db` con otra app que lo bloquee mientras probás.

- No aparece respuesta en el cliente  

  → Confirmá que el servidor esté corriendo y que el cliente se conecte a `127.0.0.1:5000`.


## Prueba rápida

1. Ejecuta `server.py`  

2. Ejecuta en otra terminal `client.py`, escribí: `Hola servidor`.  

   Deberías ver en cliente: `Mensaje recibido: <timestamp>`.  

   En servidor, logs de la conexión y escritura en DB.
   

## Captura de prueba

### Servidor recibiendo mensaje, se guarda en la base de datos y luego se cierra sesión del cliente
![Servidor](Captura/prueba.png)


## Licencia

Uso académico.

