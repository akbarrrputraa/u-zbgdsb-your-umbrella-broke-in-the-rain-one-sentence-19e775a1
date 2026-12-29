"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

make.fun bounty entry: writes exactly one sentence of 200 characters
or fewer, in the umbrella's own first-person voice, as its shameless
excuse for giving up in the one real storm.

Stdlib only. Fully deterministic: the same sentence is written every run.
"""

import os

# Final sentence: the hundred-drizzles record up front, the cheap
# gas-station build and bent rib as the almost-reasonable alibi, the
# gust outside the office as the specific moment, and the shameless
# workers'-comp punchline to close.
LINE = (
    "I survived a hundred drizzles on a bent rib, but I am a "
    "four-dollar gas-station umbrella, so when that gust flipped me "
    "outside your office I was not quitting, I was filing for "
    "workers' comp."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
