## 2024-05-23 - Tkinter Icon-Only Button Accessibility
**Learning:** Icon-only buttons in Tkinter (like "📂") lack context and accessibility without tooltips. Custom tooltip implementations are needed since Tkinter doesn't have native tooltips.
**Action:** Always add a custom `ToolTip` (like the one in `checkocr2/ui/tooltip.py`) to icon-only buttons to explain their function and provide necessary context.
