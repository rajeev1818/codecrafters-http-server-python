import socket  # noqa: F401
import threading
from writer import generate_body
from parser import parse_request, parse_headers
import os
import sys


def handle_client(sock, dir):
    data = sock.recv(1024).decode()
    path = parse_request(data)
    if path[1] == "":
        sock.send(b"HTTP/1.1 200 OK\r\n\r\n")
    elif path[1] == "echo":
        sock.send(generate_body(path[2]))
    elif path[1] == "user-agent":
        headers = parse_headers(data)
        sock.send(generate_body(headers["User-Agent"]))
    elif path[1] == "files":
        file = path[2]
        file_path = os.path.join(dir, file)
        if os.path.isfile(file_path):
            with open(file_path, "r") as f:
                content = f.read()
            sock.send(generate_body(content, 'application/octet-stream'))
        else:
            sock.send(b"HTTP/1.1 404 Not Found\r\n\r\n")
    else:
        sock.send(b"HTTP/1.1 404 Not Found\r\n\r\n")
    sock.close()


def main():
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    dir = ""
    if "--directory" in sys.argv:
        dir = sys.argv[sys.argv.index("--directory") + 1]
    while True:
        sock, adr = server_socket.accept()
        threading.Thread(target=handle_client, args=(sock,dir)).start()

if __name__ == "__main__":
    main()
