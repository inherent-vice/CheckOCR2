## 2025-02-20 - Pre-compile Regex Objects at Module Level
**Learning:** In performance-sensitive paths like OCR result cleaning, calling `re.sub` or `re.finditer` with inline string patterns incurs a dictionary cache lookup overhead for every call.
**Action:** Always extract and pre-compile regular expressions (`re.compile`) at the module scope when they are used repeatedly inside frequently called functions to eliminate unnecessary overhead.
