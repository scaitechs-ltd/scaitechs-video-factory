#!/usr/bin/env python3
"""Lasting sign-in of a language channel, locked with the YouTube client secret that only GitHub holds.

The locked file (uploads/channel_keys/it.json, es.json, fr.json) cannot be opened without the secret YT_CLIENT_SECRET.
To switch a channel off: remove the app at https://myaccount.google.com/connections and delete the file.
"""
import base64, json, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

FOLDER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads", "channel_keys")
b64, unb64 = (lambda b: base64.b64encode(b).decode()), base64.b64decode


def path(channel):
    return os.path.join(FOLDER, f"{channel}.json")


def _key(salt):
    secret = os.environ["YT_CLIENT_SECRET"]
    if len(secret) < 20:
        raise RuntimeError("YT_CLIENT_SECRET is missing or too short")
    return Scrypt(salt=salt, length=32, n=2 ** 15, r=8, p=1).derive(secret.encode())


def lock(channel, token):
    salt, nonce = os.urandom(16), os.urandom(12)
    os.makedirs(FOLDER, exist_ok=True)
    with open(path(channel), "w", encoding="utf-8") as f:
        json.dump({"channel": channel, "salt": b64(salt), "nonce": b64(nonce),
                   "locked": b64(AESGCM(_key(salt)).encrypt(nonce, token.encode(), channel.encode()))}, f, indent=1)


def unlock(channel):
    """The lasting sign-in, or an empty text when this channel has not been signed in yet."""
    if not os.path.exists(path(channel)):
        return ""
    d = json.load(open(path(channel), encoding="utf-8"))
    return AESGCM(_key(unb64(d["salt"]))).decrypt(unb64(d["nonce"]), unb64(d["locked"]), channel.encode()).decode()
