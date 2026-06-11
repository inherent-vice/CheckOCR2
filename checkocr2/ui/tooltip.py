"""Reusable Tooltip for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk


class ToolTip:
    """A tooltip that appears when hovering over a widget."""

    def __init__(self, widget: tk.Widget, text: str = "widget info", delay: int = 500) -> None:
        self.widget = widget
        self.text = text
        self.delay = delay
        self.id: str | None = None
        self.tw: tk.Toplevel | None = None
        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)
        self.widget.bind("<ButtonPress>", self.leave)

    def enter(self, _event: tk.Event[tk.Widget] | None = None) -> None:
        self.schedule()

    def leave(self, _event: tk.Event[tk.Widget] | None = None) -> None:
        self.unschedule()
        self.hidetip()

    def schedule(self) -> None:
        self.unschedule()
        self.id = self.widget.after(self.delay, self.showtip)

    def unschedule(self) -> None:
        id_ = self.id
        self.id = None
        if id_:
            self.widget.after_cancel(id_)

    def showtip(self) -> None:
        if self.tw:
            return
        # Use winfo_rootx(), winfo_rooty(), and winfo_height() for positioning
        if not self.widget.winfo_exists():
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 1

        self.tw = tk.Toplevel(self.widget)
        self.tw.wm_overrideredirect(True)
        self.tw.wm_geometry(f"+{x}+{y}")

        # Tooltip styling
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
        tw = self.tw
        self.tw = None
        if tw:
            tw.destroy()
