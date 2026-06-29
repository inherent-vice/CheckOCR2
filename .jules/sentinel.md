## 2024-05-18 - Argument Injection in Subprocess Call
**Vulnerability:** In `_open_posix_output_folder`, the `open` or `xdg-open` command was executed with user-supplied paths via `subprocess.run` without defensive termination. This could lead to argument injection if a user provided a path starting with a hyphen (e.g., `-R`).
**Learning:** External commands that accept file paths must correctly terminate their option parsing to avoid misinterpreting a file path as an option flag.
**Prevention:** For commands like `open` that support `--` terminator, append `--` before the user-supplied path argument. For commands like `xdg-open` that lack standard `--` support, ensure relative local paths starting with a hyphen are safely prepended with `./`.
