
## 2024-05-18 - Pandas Iteration Performance
**Learning:** `df.iterrows()` is very slow for large datasets because it yields Series objects, incurring significant overhead for boxing data. `df.to_dict('records')` creates simple Python dictionaries and iterates over them much faster (about 10x faster for 10,000 rows).
**Action:** When needing to iterate over Pandas DataFrame rows sequentially in performance-sensitive paths, always prefer `df.to_dict('records')` or `df.itertuples()` instead of `df.iterrows()`. Also, remember to hoist any loop-invariant dictionary lookups outside of the iteration loop.
