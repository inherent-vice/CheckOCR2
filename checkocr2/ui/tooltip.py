"""Reusable tooltip component for Tkinter UI."""

import tkinter as tk


class ToolTip:
    """A tooltip that appears when hovering over a widget."""

    def __init__(self, widget: tk.Widget, text: str, delay: int = 500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self.id = None

        self.widget.bind("<Enter>", self.schedule_show)
        self.widget.bind("<Leave>", self.hide)
        self.widget.bind("<ButtonPress>", self.hide)

    def schedule_show(self, event=None):
        """Schedule the tooltip to appear after the delay."""
        self.unschedule()
        self.id = self.widget.after(self.delay, self.show)

    def unschedule(self):
        """Cancel the scheduled tooltip appearance."""
        if self.id:
            self.widget.after_cancel(self.id)
            self.id = None

    def show(self, event=None):
        """Show the tooltip window."""
        self.unschedule()
        if self.tooltip_window or not self.text:
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self.tooltip_window = tk.Toplevel(self.widget)
        self.tooltip_window.wm_overrideredirect(True)
        self.tooltip_window.wm_geometry(f"+{x}+{y}")

        # Attempt to style consistently with modern flat appearance
        label = tk.Label(
            self.tooltip_window,
            text=self.text,
            background="#ffffe0",  # Light yellow tooltip background
            foreground="black",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 8),
            padx=4,
            pady=2,
        )
        label.pack()

    def hide(self, event=None):
        """Hide and destroy the tooltip window."""
        self.unschedule()
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None
