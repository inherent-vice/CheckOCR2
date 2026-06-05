"""Reusable ToolTip component for Tkinter widgets."""

from __future__ import annotations

import tkinter as tk


class ToolTip:
    """Provides a hover tooltip for a given Tkinter widget."""

    def __init__(self, widget: tk.Widget, text: str, delay: int = 500) -> None:
        self.widget = widget
        self.text = text
        self.delay = delay

        self.tooltip_window: tk.Toplevel | None = None
        self.after_id: str | None = None

        self.widget.bind("<Enter>", self.schedule_show)
        self.widget.bind("<Leave>", self.hide)
        self.widget.bind("<ButtonPress>", self.hide)

    def schedule_show(self, event: tk.Event | None = None) -> None:
        """Schedules the tooltip to be shown after the delay."""
        self.cancel_schedule()
        self.after_id = self.widget.after(self.delay, self.show)

    def cancel_schedule(self) -> None:
        """Cancels a pending tooltip display."""
        if self.after_id:
            self.widget.after_cancel(self.after_id)
            self.after_id = None

    def show(self) -> None:
        """Displays the tooltip window."""
        self.cancel_schedule()
        if self.tooltip_window or not self.widget.winfo_exists():
            return

        x = self.widget.winfo_rootx()
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 2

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
            font=("Segoe UI", 9),
        )
        label.pack()

    def hide(self, event: tk.Event | None = None) -> None:
        """Hides the tooltip window and cancels any pending display."""
        self.cancel_schedule()
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None
