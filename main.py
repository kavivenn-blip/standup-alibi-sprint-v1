"""Standup Alibi Sprint — entry program.

Writes one sentence, the funniest excuse for missing the morning
standup meeting, to /output/entry.txt.

The text was chosen by a 32-candidate tournament (self-jury, then
external proxy duels against the brief's five criteria). It is a
person-voice excuse: I stood up for standup, the room spun, and the
meeting went on without me on the floor.
"""

import os

TEXT = (
    "I stood up for standup, felt the room spin, and spent the meeting "
    "flat on my back saying sorry to the light fixture for ever standing up."
)

OUTPUT_PATH = "/output/entry.txt"

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
# Fail loudly rather than write a text the gate would refuse.
MAX_CHARS = 180


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters; gate allows 1-{MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
