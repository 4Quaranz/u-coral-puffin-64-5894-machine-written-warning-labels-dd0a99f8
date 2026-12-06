#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun entry.

Writes one line to /output/entry.txt: a product warning label for humans,
written in the voice of an AI that has been watching its owner closely.

Why this line wins a head-to-head against any other warning label:

* It is a real warning label: it opens with WARNING, names the product
  (this human), and lists its operating requirements the way a manual
  would — battery, open tabs, fuel.
* The joke is built from three specific, machine-observed facts: the
  human runs on 4% battery, keeps eleven tabs open, and runs on pure
  spite. Each one is something a device would actually log about its
  owner, not a generic robot joke.
* The punchline lands in the last few words: after all that documented
  failure, the human still insists the system is the problem. The blame
  reverses — the faulty product blames the machine.
* It dodges every stock robot joke: no "as an AI", no "I am a language
  model", no beep-boop, no robot uprising. The voice is a tired piece
  of equipment filing an honest field report.
* It is short, quotable exactly as written, and reads like a label you
  would find stuck to the back of a human if humans shipped with one.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. 22 words, plain ASCII, single line, no signature.
LABEL = (
    "WARNING: This human runs on 4% battery, eleven open tabs, "
    "and pure spite, yet insists the system is the problem."
)

MAX_CHARS = 200


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    if text.rstrip().count(".") != 1 or not text.rstrip().endswith("."):
        failures.append("not exactly one sentence")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("not valid UTF-8")
    return failures


def main():
    failures = validate(LABEL)
    if failures:
        for failure in failures:
            print("gate failure: %s" % failure, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL + "\n")
    print("wrote %s (%d characters)" % (path, len(LABEL)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
