# gui.py - Enigma Machine GUI
import json
import tkinter as tk
from tkinter import ttk
import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from core.machine import EnigmaMachine
from core.rotor import Rotor
from core.reflector import Reflector
from core.plugboard import Plugboard

# Load historical rotor and reflector data from config
with open(os.path.join(ROOT, "config", "rotors.json")) as f:
    _rotor_cfg = json.load(f)
ROTOR_DATA = {
    name: {"wiring": wiring, "notch": _rotor_cfg["notches"][name]}
    for name, wiring in _rotor_cfg["rotors"].items()
}

with open(os.path.join(ROOT, "config", "reflectors.json")) as f:
    REFLECTOR_DATA = json.load(f)["reflectors"]

ALPHABET = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

# Colors
BG       = "#1a1a2e"
BG_DARK  = "#0f0f1a"
PANEL    = "#16213e"
ACCENT   = "#e2b96c"
TEXT     = "#c8c8d8"
OUTPUT   = "#44ff88"
ENTRY_BG = "#0f3460"
BTN_ACT  = "#c9a84c"
MUTED    = "#555577"


class EnigmaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Enigma Machine")
        self.configure(bg=BG)
        self.resizable(False, False)
        self._configure_styles()
        self._build_ui()

    # ------------------------------------------------------------------ styles
    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TCombobox",
                         fieldbackground=ENTRY_BG,
                         background=ENTRY_BG,
                         foreground=ACCENT,
                         selectbackground=ENTRY_BG,
                         selectforeground=ACCENT,
                         arrowcolor=ACCENT,
                         borderwidth=0)
        style.map("TCombobox",
                  fieldbackground=[("readonly", ENTRY_BG)],
                  foreground=[("readonly", ACCENT)],
                  selectbackground=[("readonly", ENTRY_BG)],
                  selectforeground=[("readonly", ACCENT)])

    # ------------------------------------------------------------------ UI
    def _build_ui(self):
        pad = dict(padx=16, pady=6)

        # ── Title ──────────────────────────────────────────────────────────
        tk.Label(self, text="E N I G M A   M A C H I N E",
                 font=("Courier", 18, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(18, 2))
        tk.Label(self, text="Wehrmacht · Luftwaffe · Kriegsmarine",
                 font=("Courier", 8), bg=BG, fg=MUTED).pack(pady=(0, 10))

        # ── Rotor Configuration ────────────────────────────────────────────
        rf = self._section(self, " ⚙  Rotor Configuration ")
        rf.pack(fill=tk.X, **pad)

        self._rotor_type_vars = []
        self._rotor_pos_vars  = []
        headers = ["Left Rotor", "Middle Rotor", "Right Rotor"]

        for col, label in enumerate(headers):
            rf.columnconfigure(col, weight=1)
            inner = tk.Frame(rf, bg=PANEL)
            inner.grid(row=0, column=col, padx=14, pady=12, sticky="n")

            tk.Label(inner, text=label, font=("Courier", 9, "bold"),
                     bg=PANEL, fg=ACCENT).pack()

            tk.Label(inner, text="Type", font=("Courier", 7),
                     bg=PANEL, fg=MUTED).pack(pady=(6, 0))
            type_var = tk.StringVar(value=list(ROTOR_DATA.keys())[col])
            ttk.Combobox(inner, textvariable=type_var,
                         values=list(ROTOR_DATA.keys()),
                         width=7, state="readonly",
                         font=("Courier", 10)).pack()
            self._rotor_type_vars.append(type_var)

            tk.Label(inner, text="Start", font=("Courier", 7),
                     bg=PANEL, fg=MUTED).pack(pady=(6, 0))
            pos_var = tk.StringVar(value="A")
            ttk.Combobox(inner, textvariable=pos_var,
                         values=ALPHABET, width=7,
                         state="readonly",
                         font=("Courier", 10)).pack()
            self._rotor_pos_vars.append(pos_var)

        # ── Reflector ──────────────────────────────────────────────────────
        refF = self._section(self, " ↔  Reflector ")
        refF.pack(fill=tk.X, **pad)

        self._reflector_var = tk.StringVar(value=list(REFLECTOR_DATA.keys())[0])
        ttk.Combobox(refF, textvariable=self._reflector_var,
                     values=list(REFLECTOR_DATA.keys()),
                     width=10, state="readonly",
                     font=("Courier", 10)).pack(padx=12, pady=10, anchor="w")

        # ── Plugboard ──────────────────────────────────────────────────────
        pf = self._section(self, " ⬤  Plugboard Pairs (e.g.  AB CD EF) ")
        pf.pack(fill=tk.X, **pad)

        self._plugboard_var = tk.StringVar()
        tk.Entry(pf, textvariable=self._plugboard_var,
                 font=("Courier", 12), bg=ENTRY_BG, fg=ACCENT,
                 insertbackground=ACCENT, relief=tk.FLAT,
                 width=44).pack(padx=12, pady=10, fill=tk.X)

        # ── Input ──────────────────────────────────────────────────────────
        inf = self._section(self, " ✎  Input Message ")
        inf.pack(fill=tk.X, **pad)

        self._input_text = tk.Text(inf, height=4, font=("Courier", 12),
                                    bg=ENTRY_BG, fg=TEXT,
                                    insertbackground=TEXT, relief=tk.FLAT,
                                    wrap=tk.WORD, padx=6, pady=4)
        self._input_text.pack(padx=12, pady=10, fill=tk.X)

        # ── Buttons ────────────────────────────────────────────────────────
        bf = tk.Frame(self, bg=BG)
        bf.pack(pady=8)

        tk.Button(bf, text="▶  ENCODE / DECODE",
                  font=("Courier", 11, "bold"),
                  bg=ACCENT, fg=BG_DARK,
                  activebackground=BTN_ACT, activeforeground=BG_DARK,
                  relief=tk.FLAT, padx=22, pady=10,
                  cursor="hand2",
                  command=self._encode).grid(row=0, column=0, padx=8)

        tk.Button(bf, text="↺  RESET",
                  font=("Courier", 11, "bold"),
                  bg=MUTED, fg=ACCENT,
                  activebackground="#777799", activeforeground=ACCENT,
                  relief=tk.FLAT, padx=22, pady=10,
                  cursor="hand2",
                  command=self._reset).grid(row=0, column=1, padx=8)

        # ── Output ─────────────────────────────────────────────────────────
        of = self._section(self, " ◉  Output Message ")
        of.pack(fill=tk.X, padx=16, pady=(6, 18))

        self._output_text = tk.Text(of, height=4, font=("Courier", 12),
                                     bg=ENTRY_BG, fg=OUTPUT,
                                     insertbackground=OUTPUT, relief=tk.FLAT,
                                     wrap=tk.WORD, padx=6, pady=4,
                                     state=tk.DISABLED)
        self._output_text.pack(padx=12, pady=10, fill=tk.X)

        self._status_var = tk.StringVar(value="Ready.")
        tk.Label(self, textvariable=self._status_var,
                 font=("Courier", 8), bg=BG, fg=MUTED).pack(pady=(0, 8))

    def _section(self, parent, title):
        """Return a styled LabelFrame."""
        return tk.LabelFrame(parent, text=title,
                              font=("Courier", 9, "bold"),
                              bg=PANEL, fg=ACCENT,
                              relief=tk.RIDGE, bd=1,
                              labelanchor="nw")

    # ------------------------------------------------------------------ logic
    def _encode(self):
        message = self._input_text.get("1.0", tk.END).strip()
        if not message:
            self._status_var.set("No input.")
            return

        try:
            rotors = [
                Rotor(
                    self._rotor_type_vars[i].get(),
                    ROTOR_DATA[self._rotor_type_vars[i].get()]["wiring"],
                    ROTOR_DATA[self._rotor_type_vars[i].get()]["notch"],
                )
                for i in range(3)
            ]
            positions = "".join(var.get() for var in self._rotor_pos_vars)

            pairs_str = self._plugboard_var.get().upper().split()
            plugboard = Plugboard(pairs_str) if pairs_str else Plugboard()

            reflector = Reflector(REFLECTOR_DATA[self._reflector_var.get()])
            machine = EnigmaMachine(rotors, reflector, plugboard)
            machine.set_positions(positions)

            output = "".join(machine.encode_message(message))
            char_count = sum(c.isalpha() for c in message)
        except Exception as e:
            self._status_var.set(f"Error: {e}")
            return

        self._output_text.configure(state=tk.NORMAL)
        self._output_text.delete("1.0", tk.END)
        self._output_text.insert("1.0", output)
        self._output_text.configure(state=tk.DISABLED)
        self._status_var.set(f"{char_count} character(s) encoded.")

    def _reset(self):
        self._input_text.delete("1.0", tk.END)
        self._output_text.configure(state=tk.NORMAL)
        self._output_text.delete("1.0", tk.END)
        self._output_text.configure(state=tk.DISABLED)
        for var in self._rotor_pos_vars:
            var.set("A")
        self._plugboard_var.set("")
        self._status_var.set("Reset.")


if __name__ == "__main__":
    app = EnigmaApp()
    app.mainloop()
