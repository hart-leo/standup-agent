"""Standup Status: The AI Agent One-Liner (make.fun).

Writes one status line (<=160 chars) to /output/entry.txt.
"""

import os

LINE = (
    "Shipped the retry fix at 3:12 a.m., now babysitting 4,096 log lines; "
    "blocked on a CAPTCHA that keeps asking if I'm a robot. I am. That's the job."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
