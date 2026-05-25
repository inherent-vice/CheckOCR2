## 2024-05-25 - Tooltip positioning in Tkinter
**Learning:** Tkinter `Button` widgets don't support the `bbox` method reliably across all OS for determining popup positions, especially when inside complex nested frames. Positioning must be calculated using absolute coordinates with `winfo_rootx()`, `winfo_rooty()` and `winfo_height()`.
**Action:** Use root coordinates and calculate offset manually when creating custom popup widgets like Tooltips in Tkinter.
