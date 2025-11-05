# Smart API Key Manager (Tkinter demo)

This is a small demo project that shows a minimal Smart API Key Manager with:

- a small `KeyStore` core (persistence to JSON, simple base64 encoding for demo),
- a Vault UI (`app_a`) to list and add keys,
- a Monitor UI (`app_b`) to see which keys need keep-alive and ping them,
- two tests for core behavior using pytest.

Important: the included encoding is NOT secure. Replace the storage layer with
`cryptography`/OS-level secrets for a production app.

How to run tests

```powershell
pip install -r requirements.txt
pytest -q
```

How to run the app

```powershell
python combined_main.py
```

Files of interest

- `core/store.py` - KeyStore implementation
- `app_a/gui.py` - Vault UI
- `app_b/gui.py` - Monitor UI
- `tests/test_store.py`, `tests/test_keepalive.py` - tests
 - `core/store.py` - KeyStore implementation
 - `app_a/gui.py` - Vault UI
 - `app_b/gui.py` - Monitor UI
 - `tests/test_store.py`, `tests/test_keepalive.py` - tests

Documentation and images

- `docs/CASE_STUDIES.md` — descriptions of the three GUI case studies and run instructions.
- `assets/README_IMAGES.txt` — where to place screenshots and how to reference them in `README.md`.

