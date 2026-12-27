#!/usr/bin/env python3
"""One line said to an alarm clock by someone who will not get up.

The bargain is stacked half-asleep logic, muttered in one breath: nine
more minutes, the clock stays quiet till exactly 6:56, the shower is
traded away, and work will hear about a bus that never existed. Every
clause is a concession or a lie only a person still horizontal would
offer, and the last one is the shameless part: the excuse is already
invented before he is even awake enough to be late. No winking, no
explanation, just the negotiation losing in real time.
"""

import os

ENTRY = (
    "Nine more, deal? You stay quiet till 6:56, no shower, "
    "work hears about a bus that never existed."
)


def check_entry(line: str) -> str:
    """Gate the line before it ships: one line, 1-160 chars, no wrapper.

    The brief wants exactly one line muttered to the alarm clock. This
    check refuses multi-line text, overlong lines, and a quote wrapped
    around the whole sentence, so a future edit cannot silently break
    the format while chasing a sharper punchline. The exact time 6:56
    must stay, because snooze math with a named minute is what makes
    the bargain sound half-asleep instead of written, and the bus that
    never existed must stay last, because the invented excuse is the
    deadpan closer the whole negotiation was buying.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")
    anchors = ("Nine more, deal?", "quiet till 6:56", "no shower")
    if any(anchor not in line for anchor in anchors):
        raise ValueError("entry lost a clause of the bargain")
    if not line.endswith("never existed."):
        raise ValueError("entry lost its closer")
    return line


def main() -> None:
    line = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
