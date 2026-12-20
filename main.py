"""An out-of-office reply that has already left the building.

Entry for the make.fun bounty 'The Funniest One-Line Out-of-Office
Auto-Reply' (ikancesi, December 2026 run). The brief asks for a
single auto-reply line of 200 characters or fewer that makes the
sender laugh instead of sigh, judged head to head on the instant
laugh, punchiness, timing and originality.

This entry treats absence as a team sport. The writer is gone
until Monday, and the inbox has gone too: both of them are on a
beach, and both of them are ignoring the sender professionally.
That last word does the heavy lifting, because it keeps the
reply polite enough to send and rude enough to remember, which
is exactly the narrow corridor a great away message lives in.

The line is 159 characters, inside the 200 limit, and it never
hedges: no fake emergency contact, no apology tour, just a
sender advised to practise waiting like it is an ancient art.
"""

from pathlib import Path

ENTRY = (
    "I am out of office until Monday: if it is urgent, please practise "
    "the ancient art of waiting - my inbox and I are both on a beach, "
    "ignoring you professionally."
)


def absence_is_total(line: str) -> bool:
    """Verify the away message commits to being fully away.

    The line has to fit the brief's hard limits: one single line
    with no newline inside it, at most 200 characters long, and
    it has to name the return day, because an auto-reply without
    a return day is just a disappearance. It also has to keep
    both escapees in frame, the writer and the inbox, because
    the joke is that even the mailbox has taken annual leave.
    """
    return (
        "\n" not in line
        and 0 < len(line) <= 200
        and "until Monday" in line
        and "my inbox and I" in line
        and line.endswith("professionally.")
    )


def beach_party_size() -> int:
    """Count who has actually left for the beach in this line.

    There are exactly two confirmed departures: the writer, who
    is out of office, and the inbox, which is named as a fellow
    traveller rather than a monitored channel. Two is the whole
    joke in miniature, because a sender emailing this address
    reaches nobody at all, not even the software meant to answer.
    """
    return sum(phrase in ENTRY for phrase in ("out of office", "my inbox"))


def return_day() -> str:
    """Return the day this auto-reply promises, and only that day.

    Monday is doing quiet work in the line: it is close enough
    that a sender can survive the wait, and far enough away that
    the beach trip still counts as a trip rather than a lunch
    break. Naming it in one place keeps the promise consistent.
    """
    return "Monday"


def main() -> None:
    assert absence_is_total(ENTRY), "the auto-reply must be totally away"
    assert beach_party_size() == 2  # the writer and the inbox
    assert return_day() in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
