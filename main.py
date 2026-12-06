"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting Bitcoin in 2027 to the
grader's output file. Stdlib only.
"""

import os

def prediction_line():
    """The entry: one sentence, 105 characters, bold and testable."""
    return (
        "Bitcoin closes 2027 above $250,000, and the obituaries written "
        "for it in 2026 will read like fan fiction."
    )


def resolve_output_path():
    """Pick where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if entry_out.endswith(os.sep) or os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")

    return "/output/entry.txt"


def main():
    line = prediction_line()
    path = resolve_output_path()
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # /output may be unwritable; last resort is the working directory.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    main()
