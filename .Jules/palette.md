## 2024-06-25 - Add ToolTip for icon-only button
**Learning:** Tooltips on icon-only buttons greatly enhance UX and accessibility by providing context. The CheckOCR2 Tkinter UI has a custom `ToolTip` class in `checkocr2/ui/tooltip.py`. Mock tests like `test_file_panel.py` must have `bind` mock implementation to test effectively.
**Action:** Always add tooltips to icon-only buttons to improve clarity, using the available Tooltip class. Ensure mock widget classes correctly implement `bind`, `after`, and other UI event handlers required by tooltips to prevent test failures.
