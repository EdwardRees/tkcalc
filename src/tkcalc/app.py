"""Tkinter front end for the calculator."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from tkcalc.engine import Calculator

# (label, kind, value, row, col, colspan)
BUTTONS = [
    ("C", "clear", None, 1, 0), ("⌫", "back", None, 1, 1), ("%", "pct", None, 1, 2), ("÷", "op", "/", 1, 3),
    ("7", "digit", "7", 2, 0), ("8", "digit", "8", 2, 1), ("9", "digit", "9", 2, 2), ("×", "op", "*", 2, 3),
    ("4", "digit", "4", 3, 0), ("5", "digit", "5", 3, 1), ("6", "digit", "6", 3, 2), ("−", "op", "-", 3, 3),
    ("1", "digit", "1", 4, 0), ("2", "digit", "2", 4, 1), ("3", "digit", "3", 4, 2), ("+", "op", "+", 4, 3),
    ("±", "neg", None, 5, 0), ("0", "digit", "0", 5, 1), (".", "dot", None, 5, 2), ("=", "eq", None, 5, 3),
]

KEY_MAP = {"*": "*", "/": "/", "+": "+", "-": "-"}


class CalculatorApp(ttk.Frame):
    def __init__(self, master: tk.Tk) -> None:
        super().__init__(master, padding=8)
        self.calc = Calculator()
        self.expr_var = tk.StringVar()
        self.display_var = tk.StringVar(value="0")
        self._build()
        self._bind_keys(master)
        self._refresh()

    def _build(self) -> None:
        self.grid(sticky="nsew")
        ttk.Label(self, textvariable=self.expr_var, anchor="e", foreground="#666",
                  font=("Helvetica", 12)).grid(row=0, column=0, columnspan=4, sticky="ew")
        self.display_label = ttk.Label(self, textvariable=self.display_var, anchor="e",
                                       font=("Helvetica", 32))
        self.display_label.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(18, 8))
        for label, kind, value, r, c in BUTTONS:
            ttk.Button(self, text=label, width=5,
                       command=lambda k=kind, v=value: self.press(k, v)
                       ).grid(row=r, column=c, sticky="nsew", padx=2, pady=2, ipady=10)
        for i in range(4):
            self.columnconfigure(i, weight=1)
        for i in range(1, 6):
            self.rowconfigure(i, weight=1)
        self.master.columnconfigure(0, weight=1)
        self.master.rowconfigure(0, weight=1)

    def _bind_keys(self, root: tk.Tk) -> None:
        root.bind("<Key>", self._on_key)
        for seq in ("<Return>", "<KP_Enter>"):
            root.bind(seq, lambda e: self.press("eq"))
        root.bind("<BackSpace>", lambda e: self.press("back"))
        root.bind("<Escape>", lambda e: self.press("clear"))

    def _on_key(self, event: tk.Event) -> None:
        ch = event.char
        if ch.isdigit() and ch.isascii():
            self.press("digit", ch)
        elif ch in KEY_MAP:
            self.press("op", KEY_MAP[ch])
        elif ch in (".", ","):
            self.press("dot")
        elif ch == "=":
            self.press("eq")
        elif ch == "%":
            self.press("pct")

    def press(self, kind: str, value: str | None = None) -> None:
        c = self.calc
        {
            "digit": lambda: c.digit(value),
            "dot": c.decimal_point,
            "op": lambda: c.operator(value),
            "eq": c.equals,
            "clear": c.clear,
            "back": c.backspace,
            "neg": c.negate,
            "pct": c.percent,
        }[kind]()
        self._refresh()

    def _refresh(self) -> None:
        text = self.calc.display
        self.display_var.set(text)
        size = 32 if len(text) <= 12 else 22 if len(text) <= 18 else 14
        self.display_label.configure(font=("Helvetica", size))
        self.expr_var.set(self.calc.expression)


def main() -> None:
    root = tk.Tk()
    root.title("Calculator")
    root.minsize(300, 380)
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
