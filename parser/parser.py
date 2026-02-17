

def parse_request(request: str) -> str:
    path = request.split(" ")[1]
    return path.split("/")