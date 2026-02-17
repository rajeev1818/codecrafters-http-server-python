

def generate_body(content: str, content_compression=None, content_type='text/plain') -> bytes:
    headers = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}\r\nContent-Length: {len(content)}\r\n"
    if content_compression:
        headers += f"Content-Encoding: {content_compression}\r\n"
    response = f"{headers}\r\n{content}"
    return response.encode()