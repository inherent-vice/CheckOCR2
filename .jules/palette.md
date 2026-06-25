## 2025-06-25 - Tkinter Tooltip Requirements

**Learning:** Added tooltips to icon-only buttons to improve accessibility. Tkinter tooltips require specific multi-event binding (`<Enter>`, `<Leave>`, `<FocusIn>`, `<FocusOut>`) to fully support keyboard accessibility, and `winfo_exists` / `winfo_rootx` properties must be fully mocked out in test fakes (like `FakeWidget`) to prevent `AttributeError` during test runs.

**Action:** Whenever adding UI tooltips to Tkinter applications, guarantee that test fakes implement the required position and existence geometry methods, and ensure `<FocusIn>` and `<FocusOut>` are bound to support keyboard-only users.
