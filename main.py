#!/usr/bin/env python3
"""The One Percent Excuse.

Writes exactly one line to entry.txt in the output directory:
the excuse a laptop gives for dying at 1% battery.
"""

import os

LINE = (
    "My last electron is reserved for the caps-lock LED so you can "
    "find me in the dark inside the overhead bin."
)


def write_entry(output_dir: str) -> str:
    """Write the excuse line to entry.txt inside output_dir.

    Creates the directory if needed, never deletes it, and returns
    the path that was written.
    """
    os.makedirs(output_dir, exist_ok=True)
    if not os.path.isdir(output_dir):
        raise NotADirectoryError(f"output path is not a directory: {output_dir}")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return entry_path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
