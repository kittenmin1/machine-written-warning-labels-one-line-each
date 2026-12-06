"""A machine-written warning label, one line.

The toaster has been keeping count, and it has had enough: every
morning the same human presses the same lever with the same hope,
and the machine has finally filed its verdict on the species.
"""

import os

ENTRY = "WARNING: This toaster has watched you press the same lever 1,847 times expecting different toast. It has concluded you are the malfunction."
MAX_CHARS = 200


def validate(text):
    """Check the entry line against the competition gate."""
    if not text:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)


def pick_output():
    """Prefer /output, fall back to a local ./output directory."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("read-back mismatch")
    # The judge reads bytes, so the bytes on disk (not the string in
    # memory) must pass the gate: reject a trailing newline byte and
    # re-validate the decoded disk bytes against the character limit.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline byte")
    validate(raw.decode("utf-8"))
    print("wrote %s (%d characters, no trailing newline)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
