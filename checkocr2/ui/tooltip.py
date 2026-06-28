"""Reusable ToolTip widget for CheckOCR2 UI."""

import tkinter as tk


class ToolTip:
    """Create a tooltip for a given widget."""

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

    def schedule(self, event: object = None) -> None:
        self.unschedule()
        self._id = self.widget.after(self.delay, self.showtip)

    def unschedule(self, event: object = None) -> None:
        id_ = self._id
        self._id = None
        if id_:
            self.widget.after_cancel(id_)
        self.hidetip()

    def showtip(self) -> None:
        if self.tw:
            return
        if not self.widget.winfo_exists():
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 20

        self.tw = tk.Toplevel(self.widget)
        self.tw.wm_overrideredirect(True)
        self.tw.wm_geometry(f"+{x}+{y}")

        label = tk.Label(
            self.tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9),
        )
        label.pack(ipadx=1)

    def hidetip(self) -> None:
        if self.tw:
            self.tw.destroy()
            self.tw = None
