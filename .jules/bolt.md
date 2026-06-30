## 2024-05-24 - Pandas iteration overhead
**Learning:** Using `df.iterrows()` inside performance-sensitive paths like `load_grid_rows` creates significant overhead. Iterating over `df.to_dict('records')` is nearly 10x faster for larger datasets.
**Action:** Replace `df.iterrows()` with `df.to_dict('records')` in Pandas processing functions to avoid unnecessary overhead.
