## 2024-05-25 - Python Regex Pre-compilation and Fast Paths
**Learning:** Pre-compiling `re` regular expressions at the module scope avoids dict cache lookup overhead during function calls, leading to measurable performance improvements. Adding a fast path to return early when strings already match an expected format avoids expensive string replacement and substitution operations.
**Action:** Always consider pre-compiling regular expressions when they are repeatedly evaluated in performance-sensitive functions. Check if a fast path can be used to skip expensive normalizations.
