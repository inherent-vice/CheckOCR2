## 2024-06-11 - iterrows Overhead in Pandas DataFrames
**Learning:** Pandas `df.iterrows()` iterates row-by-row and constructs a `Series` object for each iteration, causing immense overhead, especially for larger arrays.
**Action:** Always prefer `df.to_dict('records')` (or `itertuples()` when appropriate) for iterating over Pandas DataFrames. Additionally, hoist any static dict `get` calls and conditions out of the loop block.
