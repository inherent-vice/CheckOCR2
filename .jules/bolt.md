
## 2025-06-01 - Pandas iterrows() Overhead
**Learning:** Iterating over a Pandas DataFrame using `df.iterrows()` in tight loops is extremely slow because it creates a new Pandas Series object for every single row.
**Action:** Always prefer `df.to_dict('records')` (or `itertuples()` if column names are valid Python identifiers) for row-by-row iteration when returning or processing data as standard Python types.
