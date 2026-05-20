## 2024-05-20 - Adding ToolTips requires mock event support
**Learning:** Mock UI test objects (like `FakeWidget` in Tkinter unit tests) need event binding support (`bind`) to prevent test failures when introducing event-based UX enhancements like `ToolTip`s (which rely on `<Enter>` and `<Leave>`).
**Action:** Always ensure test fakes implement `.bind` when adding tooltip or hover interactions to UI components.
