## 2024-06-11 - Optimize Pandas iteration in load_grid_rows
**Learning:** `df.to_dict('records')` is significantly faster than `df.iterrows()` when iterating over a DataFrame in Python, reducing row iteration time by ~12x. Creating pandas Series objects for each row introduces significant overhead in performance-sensitive paths like loading large Excel files.
**Action:** When iterating over Pandas DataFrames in performance-sensitive paths, prefer `df.to_dict('records')` over `df.iterrows()` to reduce overhead, and always hoist loop-invariant lookups outside the iteration block.
