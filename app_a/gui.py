"""Vault UI (App A)

Simple Tkinter-based vault UI that lists keys from the core KeyStore and allows
adding a new key. This UI is intentionally small: business logic lives in
`core.store.KeyStore` so it can be unit-tested without GUI automation.
"""
import tkinter as tk
from tkinter import Frame, Listbox, Entry, Button, Label, StringVar, END, Scrollbar, VERTICAL, RIGHT, Y
from core.store import KeyStore


class VaultUI(Frame):
    """Basic vault UI for listing and adding keys."""

    def __init__(self, master=None, store: KeyStore = None):
        super().__init__(master)
        self.master = master
        # do not pack here; caller (or __main__) should pack this UI so the
        # combined runner can control layout
        self.store = store or KeyStore.load_default()
        self._build()

    def _build(self):
        Label(self, text="API Keys Vault").pack()
        # listbox with vertical scrollbar so content is visible
        lb_frame = Frame(self)
        lb_frame.pack(fill="both", expand=True)
        self.listbox = Listbox(lb_frame, width=50)
        sb = Scrollbar(lb_frame, orient=VERTICAL, command=self.listbox.yview)
        self.listbox.config(yscrollcommand=sb.set)
        self.listbox.pack(side=RIGHT, fill="both", expand=True)
        sb.pack(side=RIGHT, fill=Y)

        self.name_var = StringVar()
        self.secret_var = StringVar()
        self.provider_var = StringVar()

        Label(self, text="Name:").pack()
        Entry(self, textvariable=self.name_var).pack(fill="x")
        Label(self, text="Secret:").pack()
        Entry(self, textvariable=self.secret_var, show="*").pack(fill="x")
        Label(self, text="Provider:").pack()
        Entry(self, textvariable=self.provider_var).pack(fill="x")

        Button(self, text="Add Key", command=self.add_key).pack(fill="x", pady=(6, 0))
        Button(self, text="Refresh", command=self.refresh).pack(fill="x")

        self.refresh()

    def add_key(self):
        name = self.name_var.get().strip() or "Unnamed"
        secret = self.secret_var.get().strip() or ""
        provider = self.provider_var.get().strip() or "generic"
        self.store.add_key(name=name, secret=secret, provider=provider)
        self.store.save_default()
        self.name_var.set("")
        self.secret_var.set("")
        self.provider_var.set("")
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, END)
        for item in self.store.list_keys():
            line = f"{item['id']} | {item['name']} | {item['provider']} | last_used={item.get('last_used')}"
            self.listbox.insert(END, line)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Vault UI")
    ui = VaultUI(master=root)
    ui.pack(fill="both", expand=True)
    root.mainloop()
