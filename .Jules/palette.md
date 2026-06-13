## 2024-05-19 - Accessible Tooltips for Tkinter UIs

**Learning:** When implementing hover tooltips in Tkinter, simply using `<Enter>` and `<Leave>` is not enough for accessibility. To ensure keyboard accessibility, we must also bind `<FocusIn>` and `<FocusOut>` events so that users navigating via the `Tab` key can see the tooltips. Furthermore, tooltips must not steal focus when they appear, so setting `tw.attributes("-topmost", True)` rather than taking focus is critical. Also, mock test objects in test suites (`FakeWidget`) need stub methods like `bind`, `after`, `after_cancel`, `winfo_exists`, `winfo_rootx`, `winfo_rooty`, and `winfo_height` to prevent test failures when tooltips are attached.

**Action:** When implementing custom tooltips or hover interactions in a Tkinter UI, always bind keyboard focus events in addition to mouse hover events. For the tests, mock any Tkinter widget query or delay methods to ensure testing stability.
