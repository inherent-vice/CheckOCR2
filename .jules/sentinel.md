## 2025-02-27 - Argument Injection via open and xdg-open

**Vulnerability:** Argument injection risk when passing user-controlled file paths to external commands (`open` on macOS and `xdg-open` on Linux) using `subprocess.run`. If a path starts with a hyphen (e.g., `-R`), it can be misconstrued as a command-line option, potentially leading to unauthorized operations or command execution.

**Learning:** When invoking external commands that process file paths, it's crucial to ensure that malicious paths cannot be interpreted as command options. `subprocess.run` with `shell=False` protects against shell injection but does not prevent argument injection if the command itself parses options from the provided arguments.

**Prevention:**
- For commands that support it (like macOS `open`), prepend `--` to signal the end of command-line options before passing the user-controlled path (e.g., `["open", "--", path]`).
- For commands that do not support the `--` terminator (like Linux `xdg-open`), sanitize local relative paths starting with a hyphen by prepending `./` (e.g., `./-path`).
