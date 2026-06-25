## 2024-05-18 - Fast paths bypass redundant string ops
**Learning:** For functions processing heavily formatted strings (like OCR outputs), simple common cases often undergo numerous unnecessary string manipulations (`replace`, `sub`) designed for the edge cases.
**Action:** Implement "fast paths" using pre-compiled regex `fullmatch` checks at the very start of these functions to immediately return cleanly-formatted input, bypassing the overhead of full sanitization logic.
