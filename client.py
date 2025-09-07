    # Cliente TCP para enviar mensajes al servidor
import socket

HOST = "127.0.0.1"
PORT = 5000


def iniciar_cliente():
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
    except Exception as e:
        print(f"[!] No se pudo conectar a {HOST}:{PORT} -> {e}")
        return

    print("Conectado al servidor. Escribí tus mensajes (o 'éxito' / 'exito' para salir).")

    try:
        while True:
            msg = input(">> ").strip()
            if not msg:
                continue
            client.sendall(msg.encode("utf-8"))
            if msg.lower() in ("éxito", "exito"):
                print("Cerrando conexión...")
                break
            respuesta = client.recv(1024).decode("utf-8", errors="ignore")
            print(respuesta)
    except KeyboardInterrupt:
        print("\n[!] Cliente interrumpido por el usuario")
    finally:
        client.close()


if __name__ == "__main__":
    iniciar_cliente()
