"""Tooltip implementation for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk


class ToolTip:
    """A simple tooltip for Tkinter widgets."""

    def __init__(self, widget: tk.Widget, text: str, delay: int = 500) -> None:
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tw: tk.Toplevel | None = None
        self._id: str | None = None

        self.widget.bind("<Enter>", self.schedule, add="+")
        self.widget.bind("<Leave>", self.unschedule, add="+")
        self.widget.bind("<FocusIn>", self.schedule, add="+")
        self.widget.bind("<FocusOut>", self.unschedule, add="+")

    def schedule(self, _event: tk.Event | None = None) -> None:
        self.unschedule()
        self._id = self.widget.after(self.delay, self.showtip)

    def unschedule(self, _event: tk.Event | None = None) -> None:
        if self._id is not None:
            self.widget.after_cancel(self._id)
            self._id = None
        self.hidetip()

    def showtip(self) -> None:
        if self.tw:
            return
        if not self.widget.winfo_exists():
            return
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        self.tw = tk.Toplevel(self.widget)
        self.tw.wm_overrideredirect(True)
        self.tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(
            self.tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            foreground="black",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 8, "normal"),
        )
        label.pack(ipadx=1)

    def hidetip(self) -> None:
        if self.tw:
            self.tw.destroy()
            self.tw = None
