import tempfile
from pathlib import Path
from core.store import KeyStore


def test_add_and_persist(tmp_path: Path):
    p = tmp_path / "test_keystore.json"
    ks = KeyStore(path=p)
    assert ks.list_keys() == []

    kid = ks.add_key(name="test", secret="s3cr3t", provider="demo")
    assert isinstance(kid, str)
    assert len(ks.list_keys()) == 1

    ks.save()
    # load a fresh instance
    ks2 = KeyStore(path=p)
    ks2.load()
    keys = ks2.list_keys()
    assert len(keys) == 1
    assert keys[0]["id"] == kid

