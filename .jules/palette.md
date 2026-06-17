## 2024-06-17 - Tooltips for icon-only buttons
**Learning:** In Tkinter apps without existing tooltip components, custom tooltips must be created to ensure accessibility for icon-only buttons (like folder open buttons). Tooltips require `<Enter>` and `<Leave>` bindings, and `<FocusIn>` and `<FocusOut>` bindings for keyboard navigation.
**Action:** Implement a reusable `ToolTip` class and apply it to icon-only buttons, such as `app.open_folder_btn`.
