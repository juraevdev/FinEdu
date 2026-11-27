"""Field encryption helpers + blind index for searchable PINFL."""

import base64
import hashlib
import hmac

from cryptography.fernet import Fernet
from hashlib import sha256

from app.config import get_settings


def _fernet() -> Fernet:
    # Derive a stable Fernet key from blind_index_key for MVP.
    digest = sha256(get_settings().blind_index_key.encode("utf-8")).digest()
    return Fernet(base64.urlsafe_b64encode(digest))


def encrypt_value(value: str) -> str:
    return _fernet().encrypt(value.encode("utf-8")).decode("utf-8")


def decrypt_value(token: str) -> str:
    return _fernet().decrypt(token.encode("utf-8")).decode("utf-8")


def blind_index(value: str) -> str:
    key = get_settings().blind_index_key.encode("utf-8")
    normalized = value.strip().replace(" ", "").upper()
    return hmac.new(key, normalized.encode("utf-8"), hashlib.sha256).hexdigest()
