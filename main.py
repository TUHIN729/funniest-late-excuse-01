#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes exactly one sentence — the funniest possible excuse for arriving
late to a meeting — to /output/entry.txt.

The excuse: the satnav reroutes the speaker through a wedding, and the
twist is that they cannot leave before the vows because they have already
caught the bouquet. Absurd escalation, concrete detail, spoken rhythm,
one tight sentence, twist at the end.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my satnav rerouted me straight through a "
    "wedding, and I couldn't leave before the vows because I'd already "
    "caught the bouquet."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE
    assert 1 <= len(text) <= 199, f"excuse is {len(text)} chars"
    assert text.count(".") == 1, "must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
