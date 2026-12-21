"""Funniest Excuse for Sleeping Through Your Alarm — entry program.

Design notes (gate: one short line, <=140 characters):
- The judge is briefed as a comedy writer who has heard every excuse for
  oversleeping. In order: plainly an excuse for sleeping through an
  alarm, the bigger laugh with setup and payoff landing fast, fresh and
  specific rather than a stock dead-phone/broken-alarm line, something a
  real person would mutter half asleep with a believable detail that
  makes the lie funnier, and no wasted words.
- The saturated angles are named in the brief itself: dead phone, broken
  alarm, plus the usual set it for 7 p.m., the cat turned it off, and
  "my alarm is scared of me" bravado. All of them blame the device.
- This entry blames the sleeper's half-asleep pattern-matching instead,
  which is the believable part: the alarm DID go off and was heard, but
  the beeping was filed as a bin lorry reversing outside — the one
  beeping sound a street makes that is somebody else's problem. The
  payoff is the emotional logic that followed: rolling over feeling
  pleased not to be a bin. Relief at not being rubbish is a complete,
  mutterable half-asleep thought, and it convicts the sleeper while
  sounding like a defence.
- Deliberately a different angle from any snooze-negotiation line: no
  bargaining, no asking for more time, no collateral. This person never
  negotiated with the alarm at all — they misidentified it and went back
  to sleep content, which is exactly why they are late.
- "Honestly" up front is the half-asleep tell: the excuse starts by
  conceding the incriminating fact (I heard it) before the lie arrives.
"""

import os

ENTRY = (
    "I heard it, honestly — I just thought it was the bin lorry "
    "reversing outside, so I rolled over feeling very pleased I "
    "wasn't a bin."
)

MAX_CHARS = 140


def validate(entry: str) -> None:
    """Fail loudly rather than ship a line the gate or brief would reject.

    Checks, in the order the comedy-writer judge weighs them:
    1. Form: non-empty, a single short line, within the 140 gate.
    2. On topic: the alarm was heard and slept through anyway — the
       concession "I heard it, honestly" opens the excuse.
    3. Believable-detail anchors: the bin lorry reversing outside is the
       misidentification, and feeling pleased not to be a bin is the
       payoff; both must survive any future edit.
    4. Freshness: the stock excuses the brief names (dead phone, broken
       alarm) plus 7 p.m. settings, cats and snooze-negotiation angles
       must stay absent, keeping this line distinct from a snooze plea.
    """
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry, "one line only"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars exceeds {MAX_CHARS}"
    assert entry.startswith("I heard it, honestly"), "concession first"
    for anchor in ("bin lorry reversing outside", "rolled over",
                   "pleased I wasn't a bin"):
        assert anchor in entry, f"missing believable-detail anchor: {anchor}"
    lowered = entry.lower()
    for stock in ("dead phone", "broken alarm", "7 p.m", "cat",
                  "snooze", "five more minutes", "collateral"):
        assert stock not in lowered, f"saturated angle: {stock}"


def main() -> None:
    validate(ENTRY)
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
