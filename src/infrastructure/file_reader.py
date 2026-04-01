from typing import AsyncIterator

from fastapi import UploadFile

CHUNK_SIZE = 64 * 1024


async def iter_lines(upload: UploadFile) -> AsyncIterator[str]:
    buffer = b""
    while True:
        chunk = await upload.read(CHUNK_SIZE)
        if not chunk:
            break
        buffer += chunk
        while b"\n" in buffer:
            line_bytes, buffer = buffer.split(b"\n", 1)
            yield _decode(line_bytes)
    if buffer:
        yield _decode(buffer)


def _decode(data: bytes) -> str:
    for enc in ("utf-8", "utf-16", "cp1251", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("latin-1", errors="replace")
