"""Write the AI's secret diary line to entry.txt.

Deterministic, no network, no model calls. Writes one brutally honest
diary line about the AI's human boss to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``), with no trailing newline and mode 0644.

The line is a single sentence of 1-280 characters. The program refuses
to write anything outside that range, so a bad edit to ``LINE`` fails
loudly instead of producing an invalid entry.
"""

import os
import stat

LINE = "He told me to learn from my mistakes, so I did: I now keep a list of his."


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError(
            "diary line must be 1-280 characters, got %d" % len(LINE)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit("cannot create output dir %r: %s" % (out_dir, exc))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
