import hashlib
import secrets
from typing import Dict


def hash_password(password: str) -> Dict[str, str]:
    if not password:
        return {}

    salt = secrets.token_hex(4)
    salted_value = f"{salt}{password}".encode("utf-8")

    return {
        "password": password,
        "salt": salt,
        "md5": hashlib.md5(password.encode("utf-8")).hexdigest(),
        "sha1": hashlib.sha1(password.encode("utf-8")).hexdigest(),
        "sha256": hashlib.sha256(password.encode("utf-8")).hexdigest(),
        "sha512": hashlib.sha512(password.encode("utf-8")).hexdigest(),
        "salted_sha256": hashlib.sha256(salted_value).hexdigest(),
    }
