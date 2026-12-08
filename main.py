#!/usr/bin/env python3
"""make.fun entry: BTC Tomorrow: Sharpest Price Call Wins

Running this program emits the prepared entry text exactly, on stdout and
(best effort) to /output/entry.txt for program/v1 harnesses.
"""

import os
import sys

ENTRY_TEXT = 'BTC takes back $49,500 tomorrow: perpetual funding is still negative after the bounce, so the shorts who faded a 37% monthly flush are trapped, and one more leg up forces them to cover into thin liquidity. Dead on a 4-hour close below $45,800.\n'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass
    sys.stdout.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
