"""Entry runner for the make.fun competition "Where the GPS Finally Gives Up".

Reads ``line.txt`` relative to this script's directory and deterministically
writes its exact bytes to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting
to ``/output``) with world-readable permissions (0644). Uses stdlib only.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory path from MAKEFUN_OUTPUT_DIR or /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt verbatim into the configured output directory as entry.txt."""
    # Resolve relative to main.py so invocation from another working directory still works.
    src = Path(__file__).resolve().parent / "line.txt"
    # Copy raw bytes verbatim so output never depends on locale or newline translation.
    entry_bytes = src.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    dst = output_dir / "entry.txt"
    dst.write_bytes(entry_bytes)
    # Guarantee world-readable permissions regardless of the caller's umask.
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
