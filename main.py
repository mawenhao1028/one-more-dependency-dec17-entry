"""Write one original one-line excuse for needing just one more dependency."""

import os

LINE = (
    "I've got it down to one tiny helper: 3 kB, plus the 212 things it needs."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def safe_write(text):
    """Best-effort write of a single ASCII line; never raises."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except Exception:
        pass
    try:
        with open(OUTPUT_FILE, "w", encoding="ascii", newline="\n") as fh:
            fh.write(text + "\n")
        return True
    except Exception:
        return False


def main():
    # Keep the entry a single tight line; collapse whitespace, cap at 120 chars.
    text = " ".join(LINE.split())[:120]
    safe_write(text)
    try:
        print(text)
    except Exception:
        pass


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Paranoia layer: still attempt the write, still exit 0.
        try:
            safe_write(" ".join(LINE.split())[:120])
        except Exception:
            pass
    raise SystemExit(0)
