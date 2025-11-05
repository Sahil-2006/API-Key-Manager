"""Monitor UI (App B)

Small UI that shows keys which may need a keep-alive and allows manual ping.
Relies on `core.store.KeyStore` for logic so tests can exercise behavior.
"""
import tkinter as tk
from tkinter import Frame, Listbox, Button, Label, END, Scrollbar, VERTICAL, RIGHT, Y
from datetime import datetime
from core.store import KeyStore


class MonitorUI(Frame):
    def __init__(self, master=None, store: KeyStore = None, days_threshold=7):
        super().__init__(master)
        self.master = master
        # don't pack here; caller controls layout
        self.store = store or KeyStore.load_default()
        self.days_threshold = days_threshold
        self._build()

    def _build(self):
        Label(self, text="Key Monitor").pack()
        lb_frame = Frame(self)
        lb_frame.pack(fill="both", expand=True)
        self.listbox = Listbox(lb_frame, width=80)
        sb = Scrollbar(lb_frame, orient=VERTICAL, command=self.listbox.yview)
        self.listbox.config(yscrollcommand=sb.set)
        self.listbox.pack(side=RIGHT, fill="both", expand=True)
        sb.pack(side=RIGHT, fill=Y)

        Button(self, text="Refresh", command=self.refresh).pack(fill="x")
        Button(self, text="Ping Selected", command=self.ping_selected).pack(fill="x")
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, END)
        for k in self.store.list_keys():
            needs = self.store.needs_keepalive(k['id'], days=self.days_threshold)
            line = f"{k['id']} | {k['name']} | needs_keepalive={needs} | last_used={k.get('last_used')}"
            self.listbox.insert(END, line)

    def ping_selected(self):
        sel = self.listbox.curselection()
        for i in sel:
            line = self.listbox.get(i)
            key_id = line.split("|")[0].strip()
            self.store.ping_key(key_id)
        self.store.save_default()
        self.refresh()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Monitor UI")
    ui = MonitorUI(master=root)
    ui.pack(fill="both", expand=True)
    root.mainloop()
