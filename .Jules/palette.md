## 2026-05-19 - Icon-Only Button Context
**Learning:** Icon-only buttons (like folder icons) lack accessibility and context without a tooltip. In Tkinter, the `bbox` method is not supported on Buttons, so tooltips must use `winfo_rootx()`, `winfo_rooty()`, and `winfo_height()` for correct absolute positioning.
**Action:** Always pair icon-only buttons with tooltips for context, and implement Tkinter tooltips using `winfo_*` coordinate methods instead of `bbox`.
