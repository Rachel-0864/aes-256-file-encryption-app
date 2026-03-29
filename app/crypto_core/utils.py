import os
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256

def generate_salt():
    return os.urandom(16)

def derive_key(password: str, salt: bytes) -> bytes:
    return PBKDF2(
        password,
        salt,
        dkLen=32,
        count=100000,
        hmac_hash_module=SHA256
    )