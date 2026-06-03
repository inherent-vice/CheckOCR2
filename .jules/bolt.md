## 2024-05-18 - Pandas iteration in Excel import
**Learning:** Using `df.iterrows()` inside performance-sensitive paths like `load_grid_rows` creates significant overhead. Iterating row-by-row via `df.to_dict('records')` is roughly twice as fast. Also, repeatedly calling dictionary `get` inside the iteration block is wasteful when the lookups (like column name mapping) are invariant for the dataframe.
**Action:** When iterating over Pandas DataFrames for extraction, prefer `df.to_dict('records')` over `df.iterrows()`, and always hoist loop-invariant lookups outside the iteration block.
