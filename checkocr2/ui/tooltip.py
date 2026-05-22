"""Tooltip UI helper for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk

class ToolTip:
    """Creates a tooltip for a given widget."""

    def __init__(self, widget: tk.Widget, text: str):
        self.widget = widget
        self.text = text
        self.tipwindow: tk.Toplevel | None = None
        self.id: str | None = None

        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)

    def enter(self, event: tk.Event | None = None) -> None:
        """Schedule the tooltip to show."""
        self.schedule()

    def leave(self, event: tk.Event | None = None) -> None:
        """Hide the tooltip and cancel any scheduled display."""
        self.unschedule()
        self.hidetip()

    def schedule(self) -> None:
        """Schedule the tooltip to appear after a short delay."""
        self.unschedule()
        self.id = self.widget.after(500, self.showtip)

    def unschedule(self) -> None:
        """Cancel the scheduled tooltip display."""
        if self.id:
            self.widget.after_cancel(self.id)
            self.id = None

    def showtip(self) -> None:
        """Create and display the tooltip window."""
        if self.tipwindow or not self.text:
            return

        # Calculate position relative to screen based on widget
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tipwindow = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True) # Remove window decorations
        tw.wm_geometry(f"+{x}+{y}")

        label = tk.Label(
            tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            foreground="black",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 8, "normal")
        )
        label.pack(ipadx=1)

    def hidetip(self) -> None:
        """Destroy the tooltip window."""
        tw = self.tipwindow
        self.tipwindow = None
        if tw:
            tw.destroy()
