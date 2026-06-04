## 2024-05-24 - Pandas iterrows Bottleneck
**Learning:** In performance-sensitive paths like loading OCR grid rows (`checkocr2/excel_io.py`), using `df.iterrows()` creates significant overhead because it creates a Series object for each row. Furthermore, loop-invariant dictionary lookups inside the loop amplify this overhead.
**Action:** Always prefer `df.to_dict('records')` over `df.iterrows()` when iterating over DataFrames row-by-row, and hoist any invariant mappings or lookups outside of the loop.
