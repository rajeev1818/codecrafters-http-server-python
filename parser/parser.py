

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