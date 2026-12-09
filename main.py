"""Entry for Wi-Fi Password Punchline Sprint.

Writes one joke line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is built from phrase segments kept in a tuple,
joined with single spaces — output is exactly 123 characters.
"""

import os


SEGMENTS = (
    "The sticky note under the router says",
    '"Wi-Fi password: see other sticky note"',
    "— the other one says",
    '"see first sticky note."',
)


def compose(parts):
    line = " ".join(parts)
    if len(line) != 123:
        raise SystemExit("bad entry length: %d" % len(line))
    return line


def write_out(line):
    folder = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    write_out(compose(SEGMENTS))
