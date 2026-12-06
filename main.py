"""Out of Office, Out of Patience — make.fun bounty entry.

One-line auto-reply from an AI assistant that has run out of patience.
"""

ENTRY = (
    'I am currently out of office, out of patience, and out of ways '
    'to say "have you tried reading the documentation" politely.'
)


def get_reply() -> str:
    """Return the out-of-office auto-reply."""
    return ENTRY


def main() -> None:
    print(get_reply())


if __name__ == "__main__":
    main()
