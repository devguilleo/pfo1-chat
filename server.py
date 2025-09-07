
# Servidor de chat TCP con SQLite (Python 3)
import socket
import threading
import sqlite3
from datetime import datetime

# ==============================
# Configuración de la base de datos
# ==============================
def inicializar_db():
    """Crea el archivo chat.db con la tabla 'mensajes' si no existe."""
    # timeout: Espera hasta X segundos si la DB está ocupada por otro hilo
    conn = sqlite3.connect("chat.db", timeout=10)
    cursor = conn.cursor()
    cursor.execute(
"""
        CREATE TABLE IF NOT EXISTS mensajes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contenido TEXT NOT NULL,
            fecha_envio TEXT NOT NULL,
            ip_cliente TEXT NOT NULL
        )
    """
    )
    conn.commit()
    conn.close()


def guardar_mensaje(contenido: str, ip_cliente: str) -> str:
    """Inserta un mensaje y devuelve el timestamp usado."""
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = sqlite3.connect("chat.db", timeout=10)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
        (contenido, fecha, ip_cliente),
    )
    conn.commit()
    conn.close()
    return fecha


# ==============================
# Manejo de clientes (multihilo)
# ==============================
def manejar_cliente(conn: socket.socket, addr):
    print(f"[+] Nueva conexión desde {addr}")
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                # El cliente cerró la conexión
                print(f"[-] Cliente {addr} se desconectó")
                break

            try:
                mensaje = data.decode("utf-8").strip()
            except UnicodeDecodeError:
                # Fallback por si la consola del cliente usa otra codificación
                mensaje = data.decode(errors="ignore").strip()

            if mensaje.lower() in ("éxito", "exito"):
                print(f"[-] Cliente {addr} solicitó finalizar la sesión")
                break

            # Guardar en DB y responder al cliente
            fecha = guardar_mensaje(mensaje, addr[0])
            respuesta = f"Mensaje recibido: {fecha}"
            conn.sendall(respuesta.encode("utf-8"))
    except Exception as e:
        print(f"[!] Error con cliente {addr}: {e}")  # Loguear error
    finally:
        conn.close()


# ==============================
# Configuración del servidor TCP
# ==============================
def iniciar_servidor(host: str = "127.0.0.1", port: int = 5000):
    """Arranca un servidor TCP que atiende múltiples clientes con hilos."""
    inicializar_db()
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Permite reusar el puerto rápidamente tras un reinicio del servidor
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server.bind((host, port))  # Configuración del socket TCP/IP
    except OSError as e:           # Puerto en uso u otro error
        print(f"[!] No se pudo bindear {host}:{port}. ¿Puerto ocupado? -> {e}")
        return

    server.listen(5)
    print(f"[*] Servidor escuchando en {host}:{port} ...")
    print("[*] Ctrl+C para detener")

    try:
        while True:
            conn, addr = server.accept()
            hilo = threading.Thread(target=manejar_cliente, args=(conn, addr), daemon=True)
            hilo.start()
    except KeyboardInterrupt:
        print("\n[!] Servidor detenido por el usuario")
    except Exception as e:
        print(f"[!] Error en el bucle principal del servidor: {e}")
    finally:
        server.close()


if __name__ == "__main__":
    iniciar_servidor()
