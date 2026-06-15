
## 2024-06-15 - Pandas Iteration Performance
**Learning:** In performance-sensitive paths like Excel loading (`load_grid_rows`), using `df.iterrows()` adds massive overhead by creating a `pd.Series` object for every single row. Hoisting loop-invariant dictionary lookups and switching to `df.to_dict('records')` drastically improves performance (observed ~10-15x faster extraction in benchmark) while maintaining identical extraction logic.
**Action:** When extracting data row-by-row from Pandas DataFrames in production code, always prefer `df.to_dict('records')` over `df.iterrows()` and hoist loop invariants.
