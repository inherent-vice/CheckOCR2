## 2024-05-18 - Pandas iteration optimization in checkocr2/excel_io.py
**Learning:** Using `df.iterrows()` when iterating over Pandas DataFrames in performance-sensitive paths like Excel file loading (`load_grid_rows`) adds massive overhead. Additionally, repeated dictionary lookups inside loops slow execution down.
**Action:** Replaced `df.iterrows()` with `df.to_dict('records')` and hoisted loop-invariant lookups (`col_map.get`) outside the iteration block. Always check for `iterrows` when dealing with DataFrames and prefer `to_dict` or vectorized operations where possible.
