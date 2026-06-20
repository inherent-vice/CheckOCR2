import tkinter as tk


class ToolTip:
    """A reusable tooltip class for Tkinter widgets."""

    def __init__(self, widget: tk.Widget, text: str, delay: int = 500):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tooltip_window = None
        self.id = None

        # Bind events for mouse and keyboard accessibility
        self.widget.bind("<Enter>", self.schedule)
        self.widget.bind("<Leave>", self.hide)
        self.widget.bind("<FocusIn>", self.schedule)
        self.widget.bind("<FocusOut>", self.hide)
        self.widget.bind("<ButtonPress>", self.hide)

    def schedule(self, event=None) -> None:
        self.unschedule()
        self.id = self.widget.after(self.delay, self.show)

    def unschedule(self) -> None:
        id_ = self.id
        self.id = None
        if id_:
            self.widget.after_cancel(id_)

    def show(self, event=None) -> None:
        self.unschedule()
        if not self.widget.winfo_exists():
            return
        if self.tooltip_window:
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
            foreground="#000000",
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 9, "normal"),
        )
        label.pack(ipadx=4, ipady=2)

    def hide(self, event=None) -> None:
        self.unschedule()
        tw = self.tooltip_window
        self.tooltip_window = None
        if tw:
            tw.destroy()
