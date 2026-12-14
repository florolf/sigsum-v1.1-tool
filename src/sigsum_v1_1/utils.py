import base64
import hashlib

def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def b64enc(data: bytes) -> str:
    return base64.b64encode(data).decode('ascii')
