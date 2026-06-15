## 2024-11-20 - Tkinter ToolTip Constraints
**Learning:** Adding event bindings (`<Enter>`, `<Leave>`, `<FocusIn>`, `<FocusOut>`) and positional lookups (`winfo_rootx`, `winfo_rooty`) for UI components breaks test environments using mock widgets unless the mocks explicitly handle those methods.
**Action:** When adding ToolTips or complex UI bindings, ensure `tests/` containing custom mock `FakeWidget` classes are updated with mock implementations of `bind`, `after`, `after_cancel`, `winfo_exists`, `winfo_rootx`, `winfo_rooty`, and `winfo_height` to prevent test failures.
