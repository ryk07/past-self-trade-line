"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning the entrant
wishes they could send back to themselves moments before the trade
they regret most -- the 3 a.m. 25x long opened on a single green candle.
"""

import os

LINE = (
    "Hey \u2014 it's you from tomorrow: don't hit long 25x at 3 a.m. just "
    "because one green candle winked at you; that candle is bait, your "
    "stop-loss is the market's shopping list, and by sunrise you won't be "
    "a trader any more \u2014 you'll be the exit liquidity."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text and not text.isspace()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
