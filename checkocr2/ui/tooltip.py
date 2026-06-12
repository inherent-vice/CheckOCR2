"""Tooltip implementation for the CheckOCR2 Tk shell."""

from __future__ import annotations

import tkinter as tk


class ToolTip:
    def __init__(self, widget: tk.Widget, text: str):
        self.widget = widget
        self.text = text
        self.tooltip_window = None
        self.id = None

        self.widget.bind("<Enter>", self.enter)
        self.widget.bind("<Leave>", self.leave)
        self.widget.bind("<FocusIn>", self.enter)
        self.widget.bind("<FocusOut>", self.leave)

    def enter(self, event: object = None) -> None:
        self.schedule()

    def leave(self, event: object = None) -> None:
        self.unschedule()
        self.hide_tooltip()

    def schedule(self) -> None:
        self.unschedule()
        self.id = self.widget.after(500, self.show_tooltip)

    def unschedule(self) -> None:
        id = self.id
        self.id = None
        if id:
            self.widget.after_cancel(id)

    def show_tooltip(self) -> None:
        self.unschedule()
        if self.tooltip_window or not self.text:
            return

        if not self.widget.winfo_exists():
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
            relief="solid",
            borderwidth=1,
            font=("Segoe UI", 8, "normal"),
        )
        label.pack(ipadx=1)

    def hide_tooltip(self) -> None:
        tw = self.tooltip_window
        self.tooltip_window = None
        if tw:
            tw.destroy()
