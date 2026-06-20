## 2024-06-20 - Pre-compile Regex
**Learning:** Pre-compile frequently used regular expressions at the module scope to avoid dictionary cache lookup overhead during function calls. Note that benchmarking in Python 3.12 indicates chaining multiple `str.replace` calls is often faster than using `str.translate` (with `str.maketrans`) for simple character substitutions.
**Action:** When working on Python files like `checkocr2/ocr_text.py` and `checkocr2/paths.py`, I will compile `re` expressions at the module level.
