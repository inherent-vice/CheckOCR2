## 2024-05-14 - Icon-only Buttons Require Tooltips
**Learning:** Icon-only buttons in Tkinter interfaces (like the 📂 button in the file panel) lack context for screen readers and sighted users who may not recognize the icon. Adding a hover tooltip clarifies the button's purpose without cluttering the UI.
**Action:** Always pair icon-only buttons with a `ToolTip` instance, and ensure test mock widgets implement a `bind` method to support the event bindings.
