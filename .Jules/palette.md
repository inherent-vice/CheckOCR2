## 2024-05-15 - Adding Tooltips to Icon-Only Buttons
**Learning:** Icon-only buttons (like "📂") can be confusing to users if their function is not immediately clear from context.
**Action:** Implemented a reusable ToolTip class and added a tooltip to the "📂" (Open Output Folder) button in `file_panel.py` to clarify its purpose without cluttering the UI. Ensured that `FakeWidget` in the test suite implements `bind` to prevent test failures.
