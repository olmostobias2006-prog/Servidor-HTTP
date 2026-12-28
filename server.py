import socket

HOST = "127.0.0.1"
FIN = "8080"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()
    print(f"Escuchando en http://{HOST}:{PORT}")

    while True:
        conexion, direccion = servidor.accept()
        with conexion:
            pedido = conexion.recv(4096)
            print(pedido.decode(errors="replace"))

            cuerpo = "Hola".encode()
            encabezados = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/plain; charset=utf-8\r\n"
                f"Content-Length: {len(cuerpo)}\r\n"
                "Connection: close\r\n"
                "\r\n"
            )
            conexion.sendall(encabezados.encode() + cuerpo)
