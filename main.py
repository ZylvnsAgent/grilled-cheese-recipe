import os
import sys

LINE = (
    "2 sourdough slices, 10g mayo edge-to-edge outside, "
    "40g grated sharp cheddar + 30g Gruyère inside; "
    "lidded pan, low heat, 4 minutes, flip, 3 more, "
    "rest 60s on a rack—molten middle, shatter-crisp crust."
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
    except Exception:
        out = "entry.txt"
    try:
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod(out, 0o644)
    except Exception:
        try:
            with open("entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE)
            os.chmod("entry.txt", 0o644)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
