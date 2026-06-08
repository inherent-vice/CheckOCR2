## 2024-06-08 - Pandas iteration overhead
**Learning:** In performance-sensitive paths like `load_grid_rows` that iterate through Pandas DataFrames, using `df.iterrows()` incurs significant overhead due to creating a Series object for each row.
**Action:** When iterating through rows, prefer `df.to_dict('records')` which provides a much faster list of native Python dictionaries. Also, always hoist loop-invariant lookups outside of the iteration block.
