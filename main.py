"""Write the snooze excuse entry to entry.txt, exactly, with no newline."""

import os
import tempfile

ENTRY = "Five more minutes, please — my bladder and I just signed a fragile truce, and standing up would break the treaty."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry outside gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(ENTRY.encode("utf-8"))
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
