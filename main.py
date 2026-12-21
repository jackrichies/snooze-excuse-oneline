"""Snooze excuse entrypoint: emit the line for the judge, nothing else."""

import os
from pathlib import Path

LINE = (
    "Five more minutes, please — my bladder and I just signed a fragile "
    "truce, and standing up would break the treaty."
)


def emit() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    staging = folder / ".entry-staging"
    staging.write_bytes(LINE.encode())
    staging.replace(target)


if __name__ == "__main__":
    emit()
