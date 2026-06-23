## 2025-02-28 - [Argument Injection in checkocr2/ui/folder_actions.py]
 **Vulnerability:** When processing user-controlled file paths for `open` (macOS) and `xdg-open` (Linux), an attacker could provide a path starting with `-` causing arbitrary arguments to be passed.
 **Learning:** Passing arbitrary input to subprocesses without proper argument terminators like `--` can result in Argument Injection vulnerabilities.
 **Prevention:** Use `--` for commands that support it (like macOS `open`). For `xdg-open` in Linux, prepend `./` to local paths starting with a hyphen.
