## 2026-05-21 - Pandas iterrows optimization
**Learning:** Using `df.iterrows()` is a known performance anti-pattern in pandas because it creates a Series object for each row.
**Action:** Always prefer `df.to_dict('records')` for significantly faster iteration when processing row by row, and remember to hoist loop-invariant dictionary lookups.
