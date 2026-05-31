## 2024-05-31 - Pandas DataFrame Iteration Performance
**Learning:** `df.iterrows()` creates a Series object for each row, adding significant overhead (~14x slower) in tight loops compared to converting the DataFrame to a list of dictionaries with `df.to_dict("records")`.
**Action:** Always prefer `df.to_dict("records")` when iterating over Pandas DataFrames in performance-sensitive paths like `excel_io.py`. Hoist loop-invariant lookups outside the iteration block.
