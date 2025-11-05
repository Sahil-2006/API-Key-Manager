"""Rotation case study UI

Small UI that simulates key rotation: select a key, click Rotate Selected to
replace the secret and update timestamps. Demonstrates a different frontend
case study using progress and simple actions.
"""
import tkinter as tk
from tkinter import Frame, Listbox, Button, Label, END
from tkinter import ttk
from datetime import datetime, timezone
from core.store import KeyStore
import base64


class RotationUI(Frame):
    def __init__(self, master=None, store: KeyStore = None):
        super().__init__(master)
        self.store = store or KeyStore.load_default()
        self._build()

    def _build(self):
        Label(self, text="Key Rotation Simulator").pack()
        self.listbox = Listbox(self)
        self.listbox.pack(fill="both", expand=True)

        btn_frame = Frame(self)
        btn_frame.pack(fill="x")
        Button(btn_frame, text="Rotate Selected", command=self.rotate_selected).pack(side=tk.LEFT)
        Button(btn_frame, text="Refresh", command=self.refresh).pack(side=tk.LEFT)

        # simple status/progress area
        self.status = Label(self, text="Ready")
        self.status.pack(fill="x")

        self.progress = ttk.Progressbar(self, maximum=100)
        self.progress.pack(fill="x")

        self.refresh()

    def refresh(self):
        self.listbox.delete(0, END)
        for k in self.store.list_keys():
            line = f"{k['id']} | {k['name']} | last_used={k.get('last_used')}"
            self.listbox.insert(END, line)

    def rotate_selected(self):
        sel = self.listbox.curselection()
        if not sel:
            self.status.config(text="No selection")
            return
        # rotate each selected key
        for i in sel:
            line = self.listbox.get(i)
            key_id = line.split("|")[0].strip()
            k = self.store.get_key(key_id)
            if not k:
                continue
            now_iso = datetime.now(timezone.utc).isoformat()
            # new secret: base64 of rotated timestamp (demo only)
            new_secret = base64.b64encode(f"rotated-{now_iso}".encode()).decode()
            k['secret'] = new_secret
            k['created_at'] = now_iso
            k['last_used'] = now_iso
        self.store.save_default()
        # show quick progress animation
        self.progress.step(100)
        self.after(200, lambda: self.progress.step(-100))
        self.status.config(text=f"Rotated {len(sel)} key(s)")
        self.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Rotation Case Study")
    ui = RotationUI(master=root)
    ui.pack(fill="both", expand=True)
    root.mainloop()
