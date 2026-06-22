## 2024-10-24 - Tooltips for Icon-Only Buttons
**Learning:** Icon-only buttons without tooltips are inaccessible and reduce usability. In Tkinter, custom tooltip implementations require careful event binding and tracking of mock objects in tests.
**Action:** Always provide tooltips for icon-only buttons. When adding event bindings for hover/focus (e.g., `<Enter>`, `<Leave>`, `<FocusIn>`, `<FocusOut>`), update relevant test mocks (like `FakeWidget` in `tests/test_file_panel.py`) to support `bind`, `after`, `after_cancel`, and dimension queries.
