"""Reusable ToolTip component for Tkinter widgets."""
import tkinter as tk

class ToolTip:
    def __init__(self, widget: tk.Widget, text: str):
        self.widget, self.text, self.tip_window, self._id = widget, text, None, None
        for ev, fn in (("<Enter>", self.schedule), ("<Leave>", self.hide),
                       ("<FocusIn>", self.schedule), ("<FocusOut>", self.hide), ("<ButtonPress>", self.hide)):
            self.widget.bind(ev, fn, add="+")

    def schedule(self, event=None):
        self.unschedule()
        self._id = self.widget.after(500, self.show)

    def show(self):
        self.unschedule()
        if not self.widget.winfo_exists() or self.tip_window or not self.text:
            return
        x, y = self.widget.winfo_rootx() + 20, self.widget.winfo_rooty() + self.widget.winfo_height() + 5
        self.tip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        tk.Label(tw, text=self.text, bg="#ffffe0", fg="black", relief="solid", bd=1, font=("Segoe UI", 9)).pack()

    def hide(self, event=None):
        self.unschedule()
        if self.tip_window:
            self.tip_window.destroy()
            self.tip_window = None

    def unschedule(self):
        if self._id:
            self.widget.after_cancel(self._id)
            self._id = None
