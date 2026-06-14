## 2025-02-18 - Added Tooltip Class for Icon-Only Buttons
**Learning:** Icon-only buttons in Tkinter interfaces lack inherent semantic meaning or accessibility support like ARIA labels. Adding hover tooltips helps bridge this gap for sighted users and those who rely on keyboard focus.
**Action:** Created a reusable `ToolTip` class in `checkocr2/ui/tooltip.py` that listens to both `<Enter>`/`<Leave>` and `<FocusIn>`/`<FocusOut>` events for better accessibility. Always attach tooltips to icon-only buttons.
