"""Last Words at One Percent.

Writes the phone battery's last line to /output/entry.txt: one line of
plain text, UTF-8, 1-200 characters, no trailing newline. The output
directory comes from MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
from pathlib import Path

LINE = "My last bar is gone and I spent it deleting your search history. Some secrets die with me."


def gate(line: str) -> str:
    """Keep only a line the judge can read: 1-200 chars, one line, real text."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> None:
    text = gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    # The grader reads the output as another user, so the file the
    # program created is made world-readable. Only this file is chmodded;
    # the /output directory itself is the grader's and is never touched.
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
