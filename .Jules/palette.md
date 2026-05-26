## 2024-05-26 - Test Mocks for Tkinter Tooltips
**Learning:** Adding a native-feeling tooltip in Tkinter requires a custom class that relies heavily on event binding (`<Enter>`, `<Leave>`) and coordinate calculations (`winfo_rootx`, etc). This fundamentally breaks existing test mocks that aren't prepared to handle these UI-level method calls.
**Action:** Always verify test harnesses (like `FakeWidget`) and patch them to support event binding and coordinate querying *before* introducing interactive UI layers like tooltips, to ensure tests don't break on `AttributeError`.
