#!/usr/bin/env python3
"""Print one excuse for being late to work.

The line goes to stdout always. When an ``/output`` directory is
present (the judging harness provides one), the same line is also
written to ``/output/entry.txt`` with a trailing newline. A failed
file write never hides the line: stdout is the fallback of record.
"""

from pathlib import Path

EXCUSE = (
    "A film crew closed my street, cast me as a man running late, "
    "and needed eleven takes."
)
ENTRY_PATH = Path("/output/entry.txt")


def emit(entry_path: Path = ENTRY_PATH) -> str:
    """Print the excuse and mirror it to ``entry_path`` if possible."""
    print(EXCUSE, flush=True)
    if entry_path.parent.is_dir():
        try:
            entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
        except OSError:
            pass
    return EXCUSE


def main() -> int:
    emit()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
