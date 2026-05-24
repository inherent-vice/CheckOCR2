"""Reusable ToolTip component for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk

class ToolTip:
    """Creates a tooltip for a given widget."""

    def __init__(self, widget: tk.Widget, text: str) -> None:
        self.widget = widget
        self.text = text
        self.tooltip_window: tk.Toplevel | None = None
        self.id: str | None = None

        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)

    def enter(self, event: tk.Event | None = None) -> None:
        """Schedule the tooltip to appear."""
        self.schedule()

    def leave(self, event: tk.Event | None = None) -> None:
        """Unschedule and hide the tooltip."""
        self.unschedule()
        self.hidetip()

    def schedule(self) -> None:
        """Schedule the tooltip."""
        self.unschedule()
        self.id = self.widget.after(500, self.showtip)

    def unschedule(self) -> None:
        """Cancel scheduled tooltip."""
        if self.id:
            self.widget.after_cancel(self.id)
            self.id = None

    def showtip(self) -> None:
        """Display the tooltip."""
        if self.tooltip_window or not self.text:
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tooltip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")

        label = tk.Label(
            tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 8, "normal")
        )
        label.pack(ipadx=1)

    def hidetip(self) -> None:
        """Destroy the tooltip window."""
        tw = self.tooltip_window
        self.tooltip_window = None
        if tw:
            tw.destroy()
