

def generate_body(content: str, content_type='text/plain') -> bytes:
    response = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}\r\nContent-Length: {len(content)}\r\n\r\n{content}"
    return response.encode()