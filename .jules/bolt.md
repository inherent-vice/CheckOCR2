## 2024-05-24 - Pandas iterrows Anti-Pattern
**Learning:** Found multiple usages of `df.iterrows()` for iterating through pandas DataFrames in Excel loading logic (`checkocr2/excel_io.py`), which is extremely slow due to boxing each row into a Series object.
**Action:** Replace `df.iterrows()` with `df.to_dict('records')` (or `itertuples()`) for iteration when performance matters, which yields a ~10x speed improvement. Also, always remember to hoist loop-invariant dictionary lookups outside the loop.
