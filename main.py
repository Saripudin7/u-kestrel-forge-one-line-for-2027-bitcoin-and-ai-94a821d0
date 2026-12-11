# SPDX-License-Identifier: MIT
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to entry.txt in the output directory ($MAKEFUN_OUTPUT, default
/output).

The call: by the end of 2027, AI agents will pay each other in Bitcoin
more often than humans pay each other, and BTC closes the year above
$200,000. One line, plainly hedged ("I expect"), checkable by the end
of 2027: agent-to-agent Bitcoin payments versus human ones, plus a price
threshold.

Python standard library only; fully deterministic. The entry is
validated before it is written and verified again after the write, so
the file the judge reads is byte for byte the validated line.
"""
import os
import sys

ENTRY = (
    "By the end of 2027, AI agents will pay each other in Bitcoin more "
    "often than humans pay each other \u2014 and I expect BTC to close "
    "the year above $200,000."
)

MIN_CHARS = 1
MAX_CHARS = 200
# Words the line must carry so it stays on the brief: the asset, the
# actor and the year, all three, in one line.
REQUIRED_WORDS = ("Bitcoin", "AI", "2027")
OUTPUT_FILENAME = "entry.txt"


def validate(entry):
    """Check the entry against the gate: 1-200 chars, one line, on brief."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, must be %d-%d"
            % (len(entry), MIN_CHARS, MAX_CHARS)
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    for word in REQUIRED_WORDS:
        if word not in entry:
            raise ValueError("entry must mention %r" % word)


def write_entry(entry, output_dir):
    """Write the validated entry and verify the file matches it byte for byte."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    data = entry.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("written file does not match the validated entry")
    return path, len(data)


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    path, size = write_entry(ENTRY, output_dir)
    print("wrote %s (%d bytes, %d characters)" % (path, size, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
