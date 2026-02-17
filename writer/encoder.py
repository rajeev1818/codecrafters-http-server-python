import gzip


def generate_body(content: str, content_type='text/plain', content_compression=None, include_connection_close=False) -> bytes:
    body = content.encode() if isinstance(content, str) else content
    if content_compression == "gzip":
        body = gzip.compress(body)
    headers = f"HTTP/1.1 200 OK\r\nContent-Type: {content_type}\r\nContent-Length: {len(body)}\r\n"
    if include_connection_close:
        headers += "Connection: close\r\n"
    if content_compression:
        headers += f"Content-Encoding: {content_compression}\r\n"
    return headers.encode() + b"\r\n" + body