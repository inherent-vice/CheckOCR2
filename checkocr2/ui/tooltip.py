import tkinter as tk
from typing import Any, Optional

class ToolTip:
    """A simple tooltip implementation for Tkinter widgets."""

    def __init__(self, widget: tk.Widget, text: str, delay: int = 500) -> None:
        self.widget = widget
        self.text = text
        self.delay = delay
        self._after_id: Optional[str] = None
        self._tw: Optional[tk.Toplevel] = None

        self.widget.bind("<Enter>", self.schedule, add="+")
        self.widget.bind("<Leave>", self.hide, add="+")
        self.widget.bind("<ButtonPress>", self.hide, add="+")

    def schedule(self, event: Any = None) -> None:
        self.unschedule()
        self._after_id = self.widget.after(self.delay, self.show)

    def unschedule(self) -> None:
        if self._after_id:
            self.widget.after_cancel(self._after_id)
            self._after_id = None

    def show(self) -> None:
        self.unschedule()
        if not self.widget.winfo_exists():
            return

        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 5

        self._tw = tk.Toplevel(self.widget)
        self._tw.wm_overrideredirect(True)
        self._tw.wm_geometry(f"+{x}+{y}")

        label = tk.Label(
            self._tw,
            text=self.text,
            justify="left",
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9)
        )
        label.pack(ipadx=1)

    def hide(self, event: Any = None) -> None:
        self.unschedule()
        if self._tw:
            self._tw.destroy()
            self._tw = None
