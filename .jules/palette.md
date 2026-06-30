
## 2024-05-24 - Tkinter Keyboard-Accessible Tooltips
**Learning:** Tooltips in Tkinter need more than just `<Enter>` and `<Leave>` to be accessible. Keyboard navigation via tab requires explicit binding to `<FocusIn>` and `<FocusOut>`. Also, to prevent `TclError: bad window path name` on rapid interactions, tooltips must explicitly check `winfo_exists()` before rendering the popup window, and they must check `if self.tw: return` to prevent creating duplicate popup windows for multiple simultaneous events.
**Action:** When creating Tkinter tooltips for icon-only buttons, always bind all 4 events (`<Enter>`, `<Leave>`, `<FocusIn>`, `<FocusOut>`) using `add="+"` to preserve other events, and implement robust `winfo_exists()` checks before drawing `Toplevel` windows.
