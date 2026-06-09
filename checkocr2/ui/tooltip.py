"""Reusable ToolTip component for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk

class ToolTip:
    """A tooltip that appears when hovering over a widget."""

    def __init__(self, widget: tk.Widget, text: str):
        self.widget = widget
        self.text = text
        self.tooltip_window: tk.Toplevel | None = None
        self.id: str | None = None

        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)

    def enter(self, event: tk.Event[tk.Widget] | None = None) -> None:
        self.schedule()

    def leave(self, event: tk.Event[tk.Widget] | None = None) -> None:
        self.unschedule()
        self.hidetip()

    def schedule(self) -> None:
        self.unschedule()
        self.id = self.widget.after(500, self.showtip)

    def unschedule(self) -> None:
        id_ = self.id
        self.id = None
        if id_:
            self.widget.after_cancel(id_)

    def showtip(self) -> None:
        if self.tooltip_window or not self.text:
            return

        if not self.widget.winfo_exists():
            return

        # Calculate position using root coordinates to avoid bbox issues on Buttons
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tooltip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")

        # Keep tooltip on top
        try:
            tw.attributes("-topmost", True)
        except tk.TclError:
            pass

        label = tk.Label(
            tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9)
        )
        label.pack(ipadx=1)

    def hidetip(self) -> None:
        tw = self.tooltip_window
        self.tooltip_window = None
        if tw:
            tw.destroy()
