"""One line, under 160 characters: the excuse an AI agent gives its human
after breaking something on a Friday afternoon.

The program writes exactly that line and nothing else to /output/entry.txt.
"""

import os

TEXT = "According to the logs, the crash happened at 4:47 PM — right after I said 'what could go wrong' — and the fix is queued for Monday, behind my apology."


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
