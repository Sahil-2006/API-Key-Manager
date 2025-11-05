"""Combined runner for AppA and AppB.
Run this to see both widgets in one window laid out side-by-side.
"""
import tkinter as tk
from tkinter import ttk
from app_a.gui import VaultUI
from app_b.gui import MonitorUI
from app_c.gui import RotationUI
from app_d.gui import AlertsUI


def main():
    root = tk.Tk()
    root.title("Smart API Key Manager - Combined")
    # set a sensible default window size so tabs and panels are visible on open
    try:
        root.geometry("1100x650")
    except Exception:
        pass

    left_frame = tk.Frame(root)
    # Use a Notebook with two tabs (two frontend case studies)
    nb = ttk.Notebook(root)
    nb.pack(fill=tk.BOTH, expand=True)

    # small instruction banner so users notice the tabs
    instr = tk.Label(root, text="Use the tabs above to switch between case studies. The Rotation tab will be shown by default.")
    instr.pack(side=tk.TOP, fill=tk.X)

    # Tab 1: Smart API Key Manager (Vault + Monitor side-by-side)
    manager_frame = tk.Frame(nb)
    nb.add(manager_frame, text="Smart API Key Manager")
    pw = tk.PanedWindow(manager_frame, orient=tk.HORIZONTAL)
    pw.pack(fill=tk.BOTH, expand=True)
    left_lf = tk.LabelFrame(pw, text="Vault")
    right_lf = tk.LabelFrame(pw, text="Monitor")
    pw.add(left_lf)
    pw.add(right_lf)

    vault = VaultUI(master=left_lf)
    vault.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)
    monitor = MonitorUI(master=right_lf)
    monitor.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

    # Tab 2: Rotation case study
    rotation_frame = tk.Frame(nb)
    nb.add(rotation_frame, text="Rotation Case Study")
    rotation_ui = RotationUI(master=rotation_frame)
    rotation_ui.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

    # Tab 3: Alerts case study
    alerts_frame = tk.Frame(nb)
    nb.add(alerts_frame, text="Alerts Case Study")
    alerts_ui = AlertsUI(master=alerts_frame)
    alerts_ui.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

    # show Rotation tab by default (index 1)
    try:
        nb.select(1)
    except Exception:
        pass

    root.mainloop()


if __name__ == "__main__":
    main()
