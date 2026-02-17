import socket  # noqa: F401
import threading
from writer import generate_body
from parser import parse_request
import os
import sys


def handle_client(sock, dir):
    while True:
        result = parse_request(sock)
        if result is None:
            break
        method, path, version, headers, body_part = result
        connection_close = headers.get("Connection", "").lower() == "close"
        path_split = path.split("/")
        if path_split[1] == "":
            sock.send(b"HTTP/1.1 200 OK\r\n\r\n")
        elif path_split[1] == "echo":
            if "Accept-Encoding" in headers and "gzip" in headers["Accept-Encoding"].split(", "):
                sock.send(generate_body(path_split[2], content_compression="gzip", include_connection_close=connection_close))
            else:
                sock.send(generate_body(path_split[2], include_connection_close=connection_close))
        elif path_split[1] == "user-agent":
            sock.send(generate_body(headers["User-Agent"], include_connection_close=connection_close))
        elif path_split[1] == "files":
            if method == "POST":
                file_path = os.path.join(dir, path_split[2])
                with open(file_path, "wb") as f:
                    f.write(body_part)
                sock.send(b"HTTP/1.1 201 Created\r\n\r\n")
            else:
                file = path_split[2]
                file_path = os.path.join(dir, file)
                if os.path.isfile(file_path):
                    with open(file_path, "r") as f:
                        content = f.read()
                    sock.send(generate_body(content, 'application/octet-stream', include_connection_close=connection_close))
                else:
                    sock.send(b"HTTP/1.1 404 Not Found\r\n\r\n")
        else:
            sock.send(b"HTTP/1.1 404 Not Found\r\n\r\n")
        if connection_close:
            break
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
