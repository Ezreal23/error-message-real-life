#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes one single-sentence error message for an everyday human problem,
with a realistic error code, to /output/entry.txt.

The message: Error 404, the reason for entering this room not found; please
retrace your steps or accept that it is gone forever. The problem is
instantly recognisable (walking into a room and forgetting why), the code
is the most deadpan one a real system prints and it feeds the joke (the
reason is what is not found), and the funniest words sit at the end. The
humour pokes at the situation, not at anyone.
"""

import os

MESSAGE = (
    "Error 404: Reason for entering this room not found; "
    "please retrace your steps or accept that it is gone forever."
)


def main() -> None:
    # Gate check, run before writing: 1-180 characters, one sentence,
    # at most 25 words, not only whitespace, UTF-8. The message is 116
    # characters and 20 words, so it fits with room.
    assert 1 <= len(MESSAGE) <= 180, "message outside the 1-180 character gate"
    assert len(MESSAGE.split()) <= 25, "message over the 25-word limit"
    assert MESSAGE.count(".") == 1 and MESSAGE.endswith("."), (
        "message must be a single sentence"
    )
    assert "\n" not in MESSAGE and MESSAGE.strip(), "message must be one line"
    MESSAGE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
