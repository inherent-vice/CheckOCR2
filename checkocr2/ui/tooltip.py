import tkinter as tk


class ToolTip:
    def __init__(self, widget, text, delay=500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self._id = None
        self.widget.bind("<Enter>", self.schedule)
        self.widget.bind("<Leave>", self.unschedule)
        self.widget.bind("<FocusIn>", self.schedule)
        self.widget.bind("<FocusOut>", self.unschedule)

    def schedule(self, event=None):
        self.unschedule()
        self._id = self.widget.after(self.delay, self.show)

    def unschedule(self, event=None):
        id = self._id
        self._id = None
        if id:
            self.widget.after_cancel(id)
        self.hide()

    def show(self):
        if not self.widget.winfo_exists():
            return

        # Calculate position using winfo_rootx(), winfo_rooty(), and winfo_height()
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 10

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
            font=("tahoma", "8", "normal"),
        )
        label.pack(ipadx=1)

    def hide(self):
        tw = self.tooltip_window
        self.tooltip_window = None
        if tw:
            tw.destroy()
