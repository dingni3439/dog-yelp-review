"""One-line entry for make.fun bounty u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde (max 199 characters).

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. The line is 151 characters, inside the
competition's 1-199 character gate, and a single line.
"""

import os

LINE = '★★★★☆ The food is late and the walks are short, but she cries into my fur at 2 a.m. and always saves me the last bite of toast - would live here again.'

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE and LINE == LINE.strip(), "line must fit the 1-199 gate on one line"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
