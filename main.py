"""Writes the App Store listing for Alibi, a late-to-work excuse app.

The listing is fixed text: the same bytes on every run, so the entry the
judge reads is exactly the entry that was tested here.
"""

import os

LISTING = (
    "Late again? Alibi writes the excuse before your boss finishes typing "
    "'where are you?' Pick how many minutes late you are, how strict your "
    "manager is, and what really happened, then get one believable story "
    "with three backup details if they ask follow-ups. Alibi remembers "
    "every excuse you have used, so the broken elevator never breaks "
    "twice, and warns you when a story clashes with your calendar. "
    "Download Alibi and walk in late, not caught."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LISTING + "\n")


if __name__ == "__main__":
    main()
