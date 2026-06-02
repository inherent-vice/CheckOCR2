"""Tooltip implementation for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk
from typing import Any

class ToolTip:
    """A tooltip for a given widget."""

    def __init__(self, widget: Any, text: str = "widget info") -> None:
        self.widget = widget
        self.text = text
        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)
        self.widget.bind("<ButtonPress>", self.leave)
        self.id: str | None = None
        self.tw: tk.Toplevel | None = None

    def enter(self, event: Any = None) -> None:
        self.schedule()

    def leave(self, event: Any = None) -> None:
        self.unschedule()
        self.hidetip()

    def schedule(self) -> None:
        self.unschedule()
        if self.widget.winfo_exists():
            self.id = self.widget.after(500, self.showtip)

    def unschedule(self) -> None:
        _id = self.id
        self.id = None
        if _id and self.widget.winfo_exists():
            self.widget.after_cancel(_id)

    def showtip(self, event: Any = None) -> None:
        if not self.widget.winfo_exists() or self.tw:
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 1

        self.tw = tk.Toplevel(self.widget)
        self.tw.wm_overrideredirect(True)
        self.tw.wm_geometry(f"+{x}+{y}")

        # Make the window topmost
        try:
            self.tw.attributes("-topmost", True)
        except tk.TclError:
            pass

        label = tk.Label(
            self.tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9, "normal")
        )
        label.pack(ipadx=1)

        # Also hide on click inside tooltip or leave tooltip
        label.bind("<ButtonPress>", self.leave)

    def hidetip(self) -> None:
        tw = self.tw
        self.tw = None
        if tw:
            tw.destroy()
