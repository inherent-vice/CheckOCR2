"""Reusable ToolTip component for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk


class ToolTip:
    def __init__(self, widget: tk.Widget, text: str, delay: int = 500) -> None:
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window: tk.Toplevel | None = None
        self._id: str | None = None

        self.widget.bind("<Enter>", self.schedule)
        self.widget.bind("<Leave>", self.hide)
        self.widget.bind("<FocusIn>", self.schedule)
        self.widget.bind("<FocusOut>", self.hide)

    def schedule(self, event: tk.Event | None = None) -> None:
        self.unschedule()
        self._id = self.widget.after(self.delay, self.show)

    def unschedule(self) -> None:
        if self._id is not None:
            self.widget.after_cancel(self._id)
            self._id = None

    def show(self) -> None:
        self.unschedule()
        if self.tooltip_window or not self.widget.winfo_exists():
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tooltip_window = tk.Toplevel(self.widget)
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x}+{y}")

        label = tk.Label(
            self.tooltip_window,
            text=self.text,
            background="#ffffe0",
            foreground="black",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9)
        )
        label.pack()

    def hide(self, event: tk.Event | None = None) -> None:
        self.unschedule()
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None
