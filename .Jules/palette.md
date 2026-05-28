## 2024-05-19 - Added tooltip to icon-only button
**Learning:** Icon-only buttons in Tkinter can be confusing if their purpose isn't immediately obvious. We need to pair them with tooltips for better accessibility and UX. Also, Tkinter Button widgets do not support the `bbox` method. When calculating positioning for popups or tooltips on buttons, use `winfo_rootx()`, `winfo_rooty()`, and `winfo_height()` instead.
**Action:** Always add tooltips to icon-only buttons using the `ToolTip` class.
