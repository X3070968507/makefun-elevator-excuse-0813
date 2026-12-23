#!/usr/bin/env python3
"""Write one first-person elevator excuse to the entry output file.

Standard library only. The bounty asks for exactly one English line of
160 characters or fewer, in the elevator's own voice, with a concrete
petty grudge and the punchline in the back half.
"""

import os
import sys
import tempfile
from pathlib import Path

LINE = (
    "I stopped between 5 and 6 because the twins from 5 press every "
    "button every morning as a joke, and today they can sit with "
    "their choices."
)
MAX_CHARS = 160


def validate(line: str) -> None:
    """Reject anything that would break the one-line gate."""
    if not line or not line.strip():
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("line must not be wrapped in quotation marks")
    if not line.isascii() or any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must be printable ASCII")
    if "\t" in line or "  " in line:
        raise ValueError("line must use single spaces only")
    if not (line.startswith("I ") or line.startswith("I'm ")):
        raise ValueError("line must speak in the elevator's first person")
    if line[-1] not in ".!?":
        raise ValueError("line must end with sentence punctuation")


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        return Path(__file__).resolve().parent / "output" / "entry.txt"


def write_entry(line: str) -> Path:
    validate(line)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=str(target.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise RuntimeError(f"read-back mismatch for {target}")
    return target


def main() -> int:
    target = write_entry(LINE)
    print(LINE)
    print(f"{len(LINE)} characters -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
