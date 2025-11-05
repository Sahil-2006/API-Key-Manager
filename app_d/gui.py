"""Alerts case study UI

Shows expiry predictions and allows sending a simulated alert for selected keys.
"""
import tkinter as tk
from tkinter import Frame, Listbox, Button, Label, END
from core.store import KeyStore
from datetime import datetime, timezone, timedelta


class AlertsUI(Frame):
    def __init__(self, master=None, store: KeyStore = None, warn_days=7):
        super().__init__(master)
        self.store = store or KeyStore.load_default()
        self.warn_days = warn_days
        self._build()

    def _build(self):
        Label(self, text="Expiry Alerts").pack()
        self.listbox = Listbox(self)
        self.listbox.pack(fill="both", expand=True)

        btn_frame = Frame(self)
        btn_frame.pack(fill="x")
        Button(btn_frame, text="Refresh", command=self.refresh).pack(side=tk.LEFT)
        Button(btn_frame, text="Send Alert", command=self.send_alert).pack(side=tk.LEFT)

        self.status = Label(self, text="Ready")
        self.status.pack(fill="x")

        self.refresh()

    def _days_until_expiry(self, k):
        exp = k.get("expires_at")
        if not exp:
            return None
        try:
            dt = datetime.fromisoformat(exp)
        except Exception:
            return None
        delta = dt - datetime.now(timezone.utc)
        return delta.days

    def refresh(self):
        self.listbox.delete(0, END)
        for k in self.store.list_keys():
            days = self._days_until_expiry(k)
            needs = None
            if days is None:
                needs = False
            else:
                needs = days <= self.warn_days
            line = f"{k['id']} | {k['name']} | expires_in={days} | alert={needs}"
            self.listbox.insert(END, line)

    def send_alert(self):
        sel = self.listbox.curselection()
        if not sel:
            self.status.config(text="No selection to alert")
            return
        for i in sel:
            line = self.listbox.get(i)
            key_id = line.split("|")[0].strip()
            # simulated send
            print(f"ALERT sent for {key_id}")
        self.status.config(text=f"Alert sent for {len(sel)} key(s)")


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Alerts Case Study")
    ui = AlertsUI(master=root)
    ui.pack(fill="both", expand=True)
    root.mainloop()
