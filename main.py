"""Cat's Out-of-Office: one deadpan auto-reply line, written to entry.txt.

The cat has taken over the inbox while the owner is on vacation and
triages urgent matters by the only rule a cat trusts: movement.
"""

import os

LINE = (
    "The owner is away. I'm handling urgent matters "
    "in the order they stop moving."
)


def main():
    # Gate check: one line, 1-200 characters, not only white space.
    assert "\n" not in LINE and 1 <= len(LINE.strip()) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, "entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
