

def parse_request(sock):
    buffer = b""
    while b"\r\n\r\n" not in buffer:
        data = sock.recv(1024)
        if not data:
            break
        buffer += data
    header_part, body_part = buffer.split(b"\r\n\r\n", 1)
    lines = header_part.decode().split("\r\n")
    request_line = lines[0]
    method, path, version = request_line.split(" ")
    headers = {}
    for line in lines[1:]:
        key, value = line.split(":", 1)
        headers[key.strip()] = value.strip()

    content_length = int(headers.get("Content-Length", 0))

    while len(body_part) < content_length:
        data = sock.recv(1024)
        if not data:
            break
        body_part += data
    return method, path, version, headers, body_part



def parse_request(request: str) -> str:
    path = request.split(" ")[1]
    return path.split("/")


def parse_headers(request: str) -> dict:
    lines = request.split("\r\n")
    headers = {}
    for line in lines[1:]:
        if line == "":
            break
        key, value = line.split(": ", 1)
        headers[key] = value
    return headers