
## 2024-05-24 - Pandas DataFrame Iteration Bottleneck
**Learning:** In performance-sensitive paths like loading large Excel grids, iterating over a Pandas DataFrame using `df.iterrows()` creates significant overhead because it constructs a `Series` object for every single row. Using `df.to_dict('records')` avoids this overhead by providing a list of dictionaries, which can be ~10x faster for standard iteration while preserving identical index/key access patterns.
**Action:** Always prefer `df.to_dict('records')` over `df.iterrows()` for sequential processing of Pandas DataFrames, and remember to hoist loop-invariant dictionary lookups (like column name mapping) outside the iteration block to eliminate redundant operations.
