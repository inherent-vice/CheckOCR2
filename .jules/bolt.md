## 2024-05-18 - Pandas Iteration Overhead
**Learning:** Iterating over Pandas DataFrames using `df.iterrows()` wraps each row in a Pandas Series, causing massive performance overhead. In a benchmark with 10,000 rows, `iterrows()` took ~0.64s compared to ~0.06s for `df.to_dict('records')`.
**Action:** When iterating over DataFrames in performance-sensitive paths, always prefer `df.to_dict('records')` (or `itertuples()` if dictionaries aren't needed) over `iterrows()`. Always hoist loop-invariant lookups (like dictionary gets) outside the loop.
