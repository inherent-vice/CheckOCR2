## 2024-05-24 - Pandas iteration overhead
**Learning:** `df.iterrows()` in Pandas has a massive performance overhead because it constructs a new `pd.Series` object for every row.
**Action:** When iterating over Pandas DataFrames in performance-sensitive paths, prefer `df.to_dict('records')` over `df.iterrows()` to reduce overhead. Also always hoist loop-invariant lookups outside the iteration block.
