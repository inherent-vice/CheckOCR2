## 2024-06-28 - Prevent Argument Injection in POSIX File Opening
**Vulnerability:** User-controlled file paths passed to `subprocess.run` without a `--` terminator or path sanitization can lead to argument injection. In macOS, if a directory path starts with a `-`, `open` may interpret it as a flag. In Linux with `xdg-open`, it behaves similarly.
**Learning:** External commands that accept file paths as arguments are vulnerable if the path starts with a hyphen and no end-of-options delimiter is used.
**Prevention:** For commands like macOS `open`, use `--` before the path. For Linux `xdg-open`, which doesn't support `--`, prepend `./` to local paths starting with `-`.
