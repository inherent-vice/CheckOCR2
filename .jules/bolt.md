## 2026-06-12 - [Optimize DataFrame iteration in load_grid_rows]
**Learning:** In performance-sensitive paths like loading Excel rows into dictionaries, iterating over Pandas DataFrames using df.iterrows() incurs high overhead. Using df.to_dict('records') or iterating over records directly is significantly faster and more efficient. Also, lifting loop-invariant dictionary lookups outside the iteration block prevents unnecessary operations in every loop iteration.
**Action:** Replace df.iterrows() with a more performant alternative like df.to_dict('records') and hoist loop-invariant lookups.
