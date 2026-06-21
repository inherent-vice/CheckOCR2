## 2024-10-24 - POSIX Command Argument Injection
**Vulnerability:** Argument Injection via user-controlled file paths passed to `subprocess.run(["open", ...])` and `subprocess.run(["xdg-open", ...])`. If a user selected a file path starting with a hyphen (e.g., `-W`), the command line utility would parse it as a flag instead of a target path, potentially leading to unintended command execution.
**Learning:** Even when `shell=False` is used, command line tools that parse arguments can still be exploited if the leading characters of positional arguments match known flags.
**Prevention:** Always prepend the `--` end-of-options delimiter before passing user-controlled strings as positional arguments to command line tools like `open`, `xdg-open`, `rm`, `ls`, etc.
