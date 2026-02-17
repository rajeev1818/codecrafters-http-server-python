import socket  # noqa: F401
from writer import generate_body
from parser import parse_request, parse_headers

def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    # print("Logs from your program will appear here!")

    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    sock, adr = server_socket.accept() # wait for client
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

if __name__ == "__main__":
    main()
