import socket  # noqa: F401
import threading
from writer import generate_body
from parser import parse_request, parse_headers


def handle_client(sock):
    data = sock.recv(1024).decode()
    path = parse_request(data)
    if path[1] == "":
        sock.send(b"HTTP/1.1 200 OK\r\n\r\n")
    elif path[1] == "echo":
        sock.send(generate_body(path[2]))
    elif path[1] == "user-agent":
        headers = parse_headers(data)
        sock.send(generate_body(headers["User-Agent"]))
    else:
        sock.send(b"HTTP/1.1 404 Not Found\r\n\r\n")
    sock.close()


def main():
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    while True:
        sock, adr = server_socket.accept()
        threading.Thread(target=handle_client, args=(sock,)).start()

if __name__ == "__main__":
    main()
