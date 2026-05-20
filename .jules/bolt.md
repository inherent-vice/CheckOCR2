## 2024-05-20 - Faster Excel Row Parsing
**Learning:** In Pandas, iterating over rows with `df.iterrows()` incurs significant overhead due to boxing rows into Series objects. Using `df.to_dict('records')` avoids this overhead entirely.
**Action:** Always prefer `df.to_dict('records')` over `df.iterrows()` when iterating over tabular data in performance-sensitive paths like loading files, and always hoist loop-invariant lookups outside the iteration block.
