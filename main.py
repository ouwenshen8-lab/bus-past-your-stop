#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Writes exactly one sentence -- the excuse the bus itself would make for
driving right past your stop while you waved -- to /output/entry.txt.

Candidate sentences drafted for this entry:

1. "I saw you waving, honest, but the lady in seat four had just pressed
   the bell for the next stop and I have a strict one-stop-per-minute
   policy I made up just now."
   (Decent, but the joke explains itself and trails off at the end.)

2. "I would have stopped, but I was admiring myself in my own wing
   mirror -- freshly washed, route number gleaming -- and by the time
   I looked back you were just a wave in my rear window."
   (Nice image, but more wistful than funny; the turn arrives too late.)

3. "Nobody on board pulled my cord, so my little 'STOPPING' sign stayed
   dark, and without that ding I haven't the nerve to stop for anyone,
   not even you waving both arms like a windmill."
   (Strong runner-up: very bus-specific, but the windmill image fights
   the cord detail for attention.)

4. "In my defence, your wave looked exactly like the one the lollipop
   lady gives me every morning, and she has never once wanted a ride,
   only to judge my speed."
   (Funny, but it never quite says the bus drove past the stop.)

5. "I saw you waving at the stop, honest, but my driver was
   mid-sausage-roll over the steering wheel, and I simply will not
   brake while there's flaky pastry loose in my cab."
   (WINNER: unmistakably the bus talking -- smug, unbothered, first
   person -- one concrete everyday detail, and the absurd refusal
   lands as the last beat of the line instead of trailing into an
   explanation. It also keeps the waving rider and the stop in frame,
   which the brief demands. Final polish: a comma before "and" for
   the read-aloud pause, and "there's" over "there is" because a bus
   making excuses out loud contracts its words.)

The winner is the SENTENCE constant below. The gate requires UTF-8 text
of 1-280 characters in /output/entry.txt; this program validates that
(plus single-sentence / single-line) before writing anything.
"""

import os
import sys

SENTENCE = (
    "I saw you waving at the stop, honest, but my driver was "
    "mid-sausage-roll over the steering wheel, and I simply will not "
    "brake while there's flaky pastry loose in my cab."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


TERMINAL_PUNCTUATION = ".!?"
# Characters that would read as a second sentence sneaking in, or that
# have no business in a one-line entry at all.
FORBIDDEN_CHARS = "\n\r\t\v\f"


def validate(sentence):
    """Raise ValueError unless sentence passes the gate's shape rules.

    Checks, in order: type, the gate's 1-280 character window,
    not-only-whitespace, single line, no stray control characters,
    no leading/trailing or doubled spaces, UTF-8 encodability, and --
    the brief's hard rule -- exactly one sentence: a single terminal
    punctuation mark, sitting at the very end, with no other sentence
    terminator anywhere in the line.
    """
    if not isinstance(sentence, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(sentence) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(sentence))
        )
    if not sentence.strip():
        raise ValueError("entry must not be only whitespace")
    if sentence != sentence.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in sentence:
        raise ValueError("entry must not contain doubled spaces")
    for ch in FORBIDDEN_CHARS:
        if ch in sentence:
            raise ValueError("entry must be a single line of plain text")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in sentence):
        raise ValueError("entry must not contain control characters")
    try:
        sentence.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be valid UTF-8 text") from exc
    if sentence[-1] not in TERMINAL_PUNCTUATION:
        raise ValueError("entry must end with sentence punctuation")
    terminators = [ch for ch in sentence if ch in TERMINAL_PUNCTUATION]
    if len(terminators) != 1:
        raise ValueError(
            "entry must be exactly one sentence, found %d terminators"
            % len(terminators)
        )
    return sentence


def resolve_output_dir(argv):
    """argv dir override wins, then MAKEFUN_OUTPUT_DIR, then /output."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(output_dir, sentence=SENTENCE):
    validate(sentence)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(sentence + "\n")
    return path


def self_test():
    """Validate the sentence, reject known-bad shapes, round-trip a write."""
    import tempfile

    validate(SENTENCE)
    assert MIN_CHARS <= len(SENTENCE) <= MAX_CHARS
    assert "\n" not in SENTENCE and "\r" not in SENTENCE
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")

    bad_cases = [
        "",                                   # empty
        "   ",                                # only whitespace
        "x" * (MAX_CHARS + 1) + ".",          # over the gate limit
        "I drove past. Sorry about that.",    # two sentences
        "I drove past\nyour stop.",           # two lines
        "No full stop at the end",            # unterminated
        " Leading space.",                    # padded
        "Doubled  space.",                    # doubled space
    ]
    for bad in bad_cases:
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError("validate() accepted bad entry: %r" % bad)

    with tempfile.TemporaryDirectory() as tmp:
        path = write_entry(tmp)
        with open(path, "rb") as fh:
            raw = fh.read()
        text = raw.decode("utf-8")  # gate reads UTF-8; must not raise
        lines = text.splitlines()
        assert lines == [SENTENCE], lines
        assert 1 <= len(lines[0]) <= 280

    print("self-test ok: %d chars, %d bad cases rejected, "
          "temp-dir round-trip exact" % (len(SENTENCE), len(bad_cases)))
    print(SENTENCE)
    return 0


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    if "--self-test" in argv[1:]:
        return self_test()
    path = write_entry(resolve_output_dir(argv))
    print("wrote %s (%d chars)" % (path, len(SENTENCE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
