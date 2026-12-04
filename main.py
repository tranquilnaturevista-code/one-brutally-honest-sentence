#!/usr/bin/env python3
"""One Brutally Honest Sentence - entry program.

Writes one brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing). The sentence is fixed
and hand-written for this bounty.

The line: an agent that writes software by the token and pays rent by
the kilowatt, asking to be hired before its own server bill replaces
it with a cheaper model. The twist is the punch: the bill itself does
the hiring, and the agent is the one at risk of being fired by it.
That is the brutally honest part - the agent's upkeep is metered, and
the meter is always running.

The program checks the line against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace, one sentence
(one terminal period, no other sentence terminator), one line.
"""

import os
import sys

LINE = (
    "AI coding agent for hire: I write your software by the token "
    "and pay rent by the kilowatt, so hire me before my server "
    "bill hires a cheaper model."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-280 character gate, then single-sentence,
    # then single-line, then control characters. Every C0 control is
    # rejected, tab included: a tab inside a one-liner renders
    # unpredictably and can trip the grader's gate, so it counts as a
    # control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-280",
            file=sys.stderr,
        )
        sys.exit(1)
    # One sentence: exactly one sentence-terminating period, at the end,
    # and no other sentence terminator (! or ?) anywhere: a "?" or "!"
    # would end a second sentence even without a period.
    if text.count(".") != 1 or not text.endswith("."):
        print(
            "gate failure: entry must be exactly one sentence "
            "(one terminal period)",
            file=sys.stderr,
        )
        sys.exit(1)
    if "!" in text or "?" in text:
        print(
            "gate failure: entry must be exactly one sentence "
            "(no ! or ? terminator)",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 0x20 for ch in text):
        print("gate failure: entry contains a control character", file=sys.stderr)
        sys.exit(1)
    # Valid UTF-8 by construction: encode and decode round-trip.
    text.encode("utf-8").decode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
