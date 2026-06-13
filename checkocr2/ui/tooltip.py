"""Reusable tooltip component for Tkinter UI."""

import tkinter as tk


class ToolTip:
    """Provides a hover tooltip for a given Tkinter widget."""

    def __init__(self, widget: tk.Widget, text: str, delay: int = 500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tip_window = None
        self.id = None
        self.widget.bind("<Enter>", self.schedule)
        self.widget.bind("<Leave>", self.hide)
        self.widget.bind("<FocusIn>", self.schedule)
        self.widget.bind("<FocusOut>", self.hide)

    def schedule(self, event: tk.Event | None = None) -> None:
        self.unschedule()
        self.id = self.widget.after(self.delay, self.show)

    def unschedule(self) -> None:
        if self.id:
            self.widget.after_cancel(self.id)
            self.id = None

    def show(self) -> None:
        if not self.widget.winfo_exists() or self.tip_window:
            return
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        self.tip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")

        # Accessibility: set transient and focus to not steal main focus
        tw.attributes("-topmost", True)

        label = tk.Label(
            tw,
            text=self.text,
            justify=tk.LEFT,
            background="#ffffe0",
            foreground="black",
            relief=tk.SOLID,
            borderwidth=1,
            font=("Segoe UI", 9, "normal"),
            padx=4,
            pady=2,
        )
        label.pack(ipadx=1)

    def hide(self, event: tk.Event | None = None) -> None:
        self.unschedule()
        if self.tip_window:
            self.tip_window.destroy()
            self.tip_window = None
