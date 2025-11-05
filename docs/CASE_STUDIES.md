# Case Studies - Smart API Key Manager

This project includes three small Tkinter-based case studies (GUIs) demonstrating different aspects of API key management.

Tabs (in the combined runner `combined_main.py`):

1. Smart API Key Manager
   - A combined view showing:
     - Vault (left): list and add keys.
     - Monitor (right): shows keys that may need a keep-alive (last used, health).
   - Demonstrates storing and inspecting keys.

2. Rotation Case Study
   - A small UI that simulates rotating keys. Select one or more keys and click "Rotate Selected".
   - Demonstrates programmatic rotation and small progress UI.

3. Alerts Case Study
   - Shows expiry predictions and provides a "Send Alert" action (simulated).
   - Demonstrates simple alert logic and UI messaging.

How to view the GUIs

- Run the combined runner:

```powershell
cd 'd:\Tkinter Based Frontend'
python combined_main.py
```

- The app opens a window with a Notebook (tabs). On startup the Rotation tab is selected by default so you can immediately see the second case study. Use the tabs to switch between the GUIs.

Where to place screenshots and images

- Store images under the `assets/images/` folder (create it if missing). Use descriptive filenames matching the tabs, for example:
  - `assets/images/vault_monitor.png`
  - `assets/images/rotation_case.png`
  - `assets/images/alerts_case.png`

- If you prefer a simple text list describing where images are, see `assets/README_IMAGES.txt`.

Notes and next steps

- The current keystore uses base64 for demo-only secret encoding. Replace with proper encryption for real usage.
- Suggestions to enhance each case study are listed in the top-level `README.md`.
