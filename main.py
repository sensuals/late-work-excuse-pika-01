"""Second Sentence: the follow-up line after a late-to-work excuse.

This program prints one fixed App Store listing. Keeping the copy in
named parts makes each claim easy to audit against the tested entry:
the promise, the three features, and the download close.
"""

import os

PROMISE = (
    "Second Sentence writes the follow-up your boss actually reads. "
    "Anyone can say 'train delay'; we draft the next line that ends "
    "the questions: what changed, when you arrive, and what you will "
    "deliver first. Enter your delay and meeting, get 3 ready "
    "replies in 8 seconds."
)

FEATURES = [
    "Follow-ups matched to strict, curious, or silent managers",
    "Example: 'Signal fault at Mile 4; in by 9:18, budget tab open first'",
    "Rehearses the doorway question out loud",
]

CLOSE = "Download Second Sentence and survive 'and then what?'"

# A bullet, not a hyphen: the listing is read on a phone, where the
# three features need to separate at a glance.
BULLET = "\u2022"


def listing():
    rows = [PROMISE]
    rows.extend(f"{BULLET} {feature}" for feature in FEATURES)
    rows.append(CLOSE)
    return "\n".join(rows)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(listing() + "\n")


if __name__ == "__main__":
    main()
