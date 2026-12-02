"""forgetprotocol — forgetting is an explicit tombstone, not a silent delete."""
from __future__ import annotations


def fresh() -> dict:
    return {"live": {}, "tombs": []}


def remember(store: dict, key: str, body: str, author: str) -> None:
    if not key.strip() or not body.strip() or not author.strip():
        raise ValueError("key, body, and author required")
    if any(tomb["key"] == key for tomb in store["tombs"]):
        raise RuntimeError("key was forgotten")
    store["live"][key] = {"body": body.strip(), "author": author.strip()}


def forget(store: dict, key: str, reason: str, author: str) -> dict:
    if key not in store["live"]:
        raise KeyError(key)
    if not reason.strip() or not author.strip():
        raise ValueError("reason and author required")
    store["live"].pop(key)
    tomb = {"key": key, "reason": reason.strip(), "author": author.strip()}
    store["tombs"].append(tomb)
    return tomb


def recall(store: dict, key: str) -> dict:
    for tomb in store["tombs"]:
        if tomb["key"] == key:
            return {"forgotten": True, "reason": tomb["reason"], "author": tomb["author"]}
    if key not in store["live"]:
        raise KeyError(key)
    return {"forgotten": False, "body": store["live"][key]["body"]}
