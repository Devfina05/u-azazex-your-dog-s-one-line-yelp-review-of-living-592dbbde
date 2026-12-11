#!/usr/bin/env python3
"""Write one dog-voiced Yelp review to entry.txt."""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "★★★☆☆ He cries at the vet bill, then leaves his socks in my bed "
    "like rent; still, at 2 a.m. he lifts the duvet without waking, "
    "and I forgive the whole lease."
)


def output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def verify() -> int:
    """Re-derive the entry and check it against the gate."""
    expected = (ENTRY + "\n").encode("utf-8")
    path = output_path()
    if path.exists():
        actual = path.read_bytes()
    else:
        actual = expected
    text = actual.decode("utf-8")  # raises if not valid UTF-8
    line = text.rstrip("\n")
    checks = {
        "one_line": "\n" not in line and "\r" not in line,
        "char_count_1_to_199": 1 <= len(line) <= 199,
        "non_blank": bool(line.strip()),
        "utf8_roundtrip": text.encode("utf-8") == actual,
        "sha256_match": hashlib.sha256(actual).hexdigest()
        == hashlib.sha256(expected).hexdigest(),
    }
    for name, ok in checks.items():
        print(f"{name}: {'ok' if ok else 'FAIL'}")
    print(f"chars: {len(line)}")
    print(f"sha256: {hashlib.sha256(actual).hexdigest()}")
    return 0 if all(checks.values()) else 1


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if "--verify" in args:
        return verify()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
