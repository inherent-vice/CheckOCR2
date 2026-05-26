## 2024-05-26 - Prevent Command Option Injection in POSIX Folder Open
**Vulnerability:** The POSIX folder opening function (`_open_posix_output_folder`) used `subprocess.run([command, path])` which could allow a path starting with `-` to be interpreted as a command-line flag by `open` or `xdg-open`.
**Learning:** `subprocess.run` without `shell=True` is generally safe from shell command injection, but is still vulnerable to option injection if arguments start with hyphens and the command does not interpret them correctly.
**Prevention:** Always prepend `"--"` before user-controlled paths when calling POSIX commands like `open`, `xdg-open`, or similar utilities to enforce that subsequent arguments are treated as paths, not options.
