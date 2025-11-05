"""Core KeyStore for Smart API Key Manager

This file implements a small KeyStore class that manages keys and persists
them to a local JSON file. For demo purposes we use a reversible, non-secure
encoding (base64) as a "vault" — replace with a proper encryption library
like `cryptography` for real storage.
"""
from __future__ import annotations

import json
import base64
import uuid
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Optional, List, Dict


DEFAULT_STORE = Path.cwd() / "keystore.json"


def _now_iso():
    return datetime.now(timezone.utc).isoformat()


class KeyStore:
    def __init__(self, path: Path = DEFAULT_STORE):
        self.path = Path(path)
        self._data: List[Dict] = []

    @classmethod
    def load_default(cls, path: Optional[Path] = None) -> "KeyStore":
        ks = cls(path or DEFAULT_STORE)
        ks.load()
        return ks

    def load(self):
        if not self.path.exists():
            self._data = []
            return
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        self._data = raw.get("keys", [])

    def save(self):
        payload = {"keys": self._data}
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def save_default(self):
        self.save()

    def add_key(self, name: str, secret: str, provider: str = "generic", expires_at: Optional[str] = None) -> str:
        key_id = str(uuid.uuid4())
        enc = base64.b64encode(secret.encode("utf-8")).decode("ascii")
        now = _now_iso()
        item = {
            "id": key_id,
            "name": name,
            "provider": provider,
            "secret": enc,
            "created_at": now,
            "last_used": None,
            "expires_at": expires_at,
        }
        self._data.append(item)
        return key_id

    def list_keys(self) -> List[Dict]:
        # return shallow copy with decoded secret removed for safety
        out = []
        for k in self._data:
            copy = k.copy()
            # don't expose raw secret
            copy.pop("secret", None)
            out.append(copy)
        return out

    def get_key(self, key_id: str) -> Optional[Dict]:
        for k in self._data:
            if k["id"] == key_id:
                return k
        return None

    def ping_key(self, key_id: str):
        k = self.get_key(key_id)
        if not k:
            raise KeyError("unknown key")
        k["last_used"] = _now_iso()
        return True

    def needs_keepalive(self, key_id: str, days: int = 7) -> bool:
        k = self.get_key(key_id)
        if not k:
            raise KeyError("unknown key")
        last = k.get("last_used")
        if not last:
            # never used -> needs keepalive
            return True
        last_dt = datetime.fromisoformat(last)
        return (datetime.now(timezone.utc) - last_dt) > timedelta(days=days)

    def decode_secret(self, key_id: str) -> Optional[str]:
        k = self.get_key(key_id)
        if not k:
            return None
        return base64.b64decode(k.get("secret", "").encode("ascii")).decode("utf-8")
