#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry (program/v1).

The program writes exactly one sentence to /output/entry.txt: a single,
specific, kitchen-tested upgrade that turns a packet of instant noodles
into a restaurant-grade bowl.

The chosen upgrade is the ramen-shop ice shock: boil the noodles, shock
them in ice water so they firm up and spring back, then drown them in
piping-hot broth. The contrast of the ice bath against the hot broth is
what keeps every strand chewy instead of going soft and swollen the way
packet noodles usually do in the bowl.

Gate (from the competition rules): /output/entry.txt must be UTF-8 text of
1 to 180 characters, not only white space. This program validates the
sentence against that gate before it writes anything, and refuses to
write a sentence that would fail.

The output path is absolute on purpose: the grader runs this program with
a read-only working directory, so a relative path would fail. Only the
standard library is used, and the program never touches the network.
"""

from __future__ import annotations

import argparse
import os
import sys

# The entry: one sentence, 160 characters, verified against the gate.
ENTRY = (
    "Boil the noodles, shock them in ice water until they squeak and "
    "spring back, then drown them in piping-hot broth \u2014 every strand "
    "stays chewy like a ramen shop\u2019s."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def validate(text: str) -> str:
    """Check one candidate sentence against the competition gate.

    Returns the text unchanged when it passes. Raises ValueError with a
    plain explanation when it fails, so a bad sentence is never written
    out as a silent invalid entry. The checks mirror the sealed scorer:
    UTF-8 text of 1 to 180 characters, not only white space — plus two
    cheap guards of our own, one sentence only and no control characters
    that could confuse a reader or a judge.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %s" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry must not be only white space")
    n = len(text)
    if n < MIN_CHARS:
        raise ValueError("entry is empty (needs at least 1 character)")
    if n > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit" % (n, MAX_CHARS)
        )
    # One sentence: exactly one terminal full stop, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    # No control characters: the entry is plain prose, not markup.
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in ("\t",)]
    if bad:
        raise ValueError(
            "entry contains control characters: %r" % ("".join(bad),)
        )
    # Round-trip through UTF-8: the gate reads the file as UTF-8, so a
    # sentence that cannot survive the round trip must fail here first.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    return text


def read_back(path: str) -> str:
    """Read a written entry file and return its judged text.

    The writer appends one trailing newline for file hygiene; the judge
    counts the sentence, so the newline is stripped here before the
    text is re-validated. Anything else unexpected — a second line, a
    byte-order mark, undecodable bytes — fails loudly instead of being
    silently accepted.
    """
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        raw = handle.read()
    if raw.startswith("\ufeff"):
        raise ValueError("written file starts with a byte-order mark")
    text = raw.rstrip("\n")
    if "\n" in text:
        raise ValueError("written file contains more than one line")
    return validate(text)


def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Validate the sentence and write it to the absolute output path.

    Returns the number of characters written. The file is written as
    UTF-8 with a single trailing newline; the newline is not part of the
    judged text, it just keeps the file well formed for readers.
    """
    clean = validate(text)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(clean + "\n")
    return len(clean)


def report(text: str, path: str) -> str:
    """Summarise a written entry for the log: characters, bytes, path.

    Characters are what the gate counts (1–180); bytes are what the
    leaderboard's Size column shows. The two differ here because the
    sentence uses an em dash and a curly apostrophe, each multi-byte in
    UTF-8, so both numbers are worth printing.
    """
    encoded = text.encode("utf-8")
    return (
        "wrote %d characters (%d bytes) to %s\nentry: %s"
        % (len(text), len(encoded), path, text)
    )


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    """Parse the small command line: only --output and --check exist.

    --output lets a developer test into a scratch file instead of the
    real /output/entry.txt. --check validates the sentence and prints
    the report without writing anything. Neither flag is needed by the
    grader, which just runs `python3 main.py` with no arguments.
    """
    parser = argparse.ArgumentParser(
        description="Write the one-sentence noodle upgrade to /output/entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH),
        help="where to write the sentence (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the sentence and exit without writing a file",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Entry point: validate, optionally write, report, exit 0."""
    args = parse_args(argv)
    try:
        clean = validate(ENTRY)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    if args.check:
        print(report(clean, args.output) + " (not written: --check)")
        return 0
    try:
        n = write_entry(clean, args.output)
        checked = read_back(args.output)
    except OSError as exc:
        print("error: cannot write %s: %s" % (args.output, exc), file=sys.stderr)
        return 1
    except ValueError as exc:
        print("error: written file failed re-check: %s" % exc, file=sys.stderr)
        return 1
    if checked != clean:
        print("error: written file differs from the validated sentence",
              file=sys.stderr)
        return 1
    print(report(clean, args.output))
    assert n == len(clean)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
