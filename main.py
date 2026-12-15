"""Six Minutes to Three Strangers.

One-line excuse for a missed 9 AM call: present, punctual, and confidently
presenting in entirely the wrong meeting. The excuse is the message itself:
sendable as-is, no backstory, punchline in the final words.
"""

import os

LINE = (
    "Sorry \u2014 I joined the 9 AM call on time, in the wrong meeting, "
    "and presented to three strangers for six minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
