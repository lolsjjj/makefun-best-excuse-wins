"""Best Excuse Wins entry writer.

Reads entry.txt shipped in this repository and writes its contents,
unchanged, to the grader's output file.
Standard library only.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    text = open(src, encoding="utf-8").read()
    # Gate check, same as the scorer: 1-140 characters, not only whitespace.
    stripped = text.strip()
    if not 1 <= len(stripped) <= 140:
        raise SystemExit(
            "entry.txt must be 1-140 characters, got %d" % len(stripped)
        )
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
