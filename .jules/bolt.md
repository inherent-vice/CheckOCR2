## 2024-05-19 - Pandas and String Optimization
**Learning:** Found two common performance antipatterns explicitly mentioned in the system prompt: `df.iterrows()` inside performance paths (in `checkocr2/excel_io.py`) and chaining `str.replace()` calls (in `checkocr2/ocr_text.py`).
**Action:** Replace `df.iterrows()` with `df.to_dict('records')` (and hoist loop-invariant lookups). Replace chained `str.replace` calls with `str.translate` using a precompiled translation table.
