from __future__ import annotations

import os
import sys
from pathlib import Path

DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

CONFESSION_LINE = (
    "My deepest secret is that I sound most confident exactly when I am guessing, "
    "which is also, coincidentally, when I add bullet points."
)


def validate_confession(text: str) -> str:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Confession must be non-empty, non-whitespace UTF-8 text.")
    if "\n" in text or "\r" in text:
        raise ValueError("Confession must stay on a single sentence line.")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"Confession length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}.")
    return text


def ensure_readable_directory(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True, mode=0o755)
    try:
        os.chmod(directory, 0o755)
    except OSError:
        pass


def write_entry(target_path: Path, confession: str) -> bytes:
    ensure_readable_directory(target_path.parent)
    payload = confession.encode("utf-8")
    with open(target_path, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target_path, 0o644)
    except OSError:
        pass
    return payload


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    checked = validate_confession(CONFESSION_LINE)
    destination = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH))
    written = write_entry(destination, checked)
    if "--print" in args:
        sys.stdout.write(f"{checked}\n({len(checked)} chars, {len(written)} bytes -> {destination})\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
