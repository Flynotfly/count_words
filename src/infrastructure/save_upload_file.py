import tempfile
import os

from fastapi import UploadFile


CHUNK_SIZE = 64 * 1024


async def save_upload_to_temp(file: UploadFile) -> str:
    fd, path = tempfile.mkstemp(suffix=".txt")
    try:
        with os.fdopen(fd, "wb") as f:
            while True:
                chunk = await file.read(CHUNK_SIZE)
                if not chunk:
                    break
                f.write(chunk)
    except Exception:
        os.unlink(path)
        raise
    return path
