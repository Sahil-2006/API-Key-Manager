from datetime import datetime, timedelta, timezone
from pathlib import Path
from core.store import KeyStore


def test_ping_and_keepalive(tmp_path: Path):
    p = tmp_path / "keystore2.json"
    ks = KeyStore(path=p)

    kid = ks.add_key(name="k", secret="x", provider="p")
    # newly added key has no last_used -> needs keepalive
    assert ks.needs_keepalive(kid, days=1) is True

    ks.ping_key(kid)
    assert ks.get_key(kid)["last_used"] is not None

    # simulate an old last_used
    old_dt = (datetime.now(timezone.utc) - timedelta(days=10)).isoformat()
    ks.get_key(kid)["last_used"] = old_dt
    assert ks.needs_keepalive(kid, days=7) is True

    # recent last_used should not need keepalive
    ks.get_key(kid)["last_used"] = datetime.now(timezone.utc).isoformat()
    assert ks.needs_keepalive(kid, days=7) is False
