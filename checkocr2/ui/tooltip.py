"""Tooltip component for Tkinter widgets."""

import tkinter as tk


class ToolTip:
    """A tooltip that shows on hover."""

    def __init__(self, widget: tk.Widget, text: str):
        self.widget = widget
        self.text = text
        self.tooltip_window = None
        self.id = None

        # Bind events
        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)

    def enter(self, event: tk.Event = None) -> None:
        """Schedule the tooltip to show."""
        self.schedule()

    def leave(self, event: tk.Event = None) -> None:
        """Hide the tooltip."""
        self.unschedule()
        self.hide()

    def schedule(self) -> None:
        """Schedule showing the tooltip."""
        self.unschedule()
        self.id = self.widget.after(500, self.show)

    def unschedule(self) -> None:
        """Cancel scheduled tooltip."""
        id_ = self.id
        self.id = None
        if id_:
            self.widget.after_cancel(id_)

    def show(self) -> None:
        """Show the tooltip window."""
        if self.tooltip_window or not self.text:
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tooltip_window = tk.Toplevel(self.widget)
        # Remove window decorations
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x}+{y}")

        # Add label
        label = tk.Label(
            self.tooltip_window,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9),
        )
        label.pack(ipadx=1)

    def hide(self) -> None:
        """Destroy the tooltip window."""
        tw = self.tooltip_window
        self.tooltip_window = None
        if tw:
            tw.destroy()
