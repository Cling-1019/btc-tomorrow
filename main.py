#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single sentence (at most 160 characters): an exact BTC/USD closing
price for tomorrow and the one macro catalyst behind it. The line goes to
/output/entry.txt, exactly one line, no trailing newline.
"""

import os

LINE = "BTC closes tomorrow at $44,800 as the Fed's December hike and its two-more-hikes signal keep draining leveraged longs into year-end."

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# exactly one line, not only whitespace. Fail loudly instead of shipping
# an invalid entry.
if not (1 <= len(LINE) <= 160) or "\n" in LINE or not LINE.strip():
    raise ValueError("entry line violates the 160-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
