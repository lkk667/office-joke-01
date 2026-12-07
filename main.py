#!/usr/bin/env python3
"""One-Sentence Office Joke-Off entry for make.fun.

Writes a single original one-sentence office joke to /output/entry.txt.
"""

import os

JOKE = "Our manager scheduled a meeting to discuss why we have too many meetings, then booked a follow-up to review the meeting about the meetings."

MAX_CHARS = 199


def main():
    # The gate allows 1 to 199 characters; keep the entry exactly the joke,
    # with no trailing newline, so the judged text is the joke alone.
    assert 1 <= len(JOKE) <= MAX_CHARS, "joke must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
