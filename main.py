#!/usr/bin/env python3
"""Save the fixed competition entry as UTF-8, without a trailing newline.

The competition gate requires 1-300 characters of UTF-8 text.
"""

import os
from pathlib import Path

CALL = "SOL closes Dec 6 at $58.50. The -19.5% flush was a liquidation cascade on the quantum-encryption panic, not a SOL-specific break, so forced sellers are spent and dip buyers defend $50; a daily close below $50 invalidates this call."


def validate_call() -> None:
    assert 1 <= len(CALL.encode("utf-8")) <= 300, (
        "Competition gate violation: CALL must contain 1-300 UTF-8 bytes."
    )


def main() -> None:
    """Create the destination directory and write the exact entry bytes."""
    validate_call()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    entry = CALL.encode("utf-8")
    destination.joinpath("entry.txt").write_bytes(entry)


if __name__ == "__main__":
    main()
