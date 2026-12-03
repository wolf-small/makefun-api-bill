"""Apology message from a coding agent that burned the API budget.

make.fun's gate for this bounty accepts UTF-8 text of 1 to 140
characters at /output/entry.txt; the message is checked first.
"""

from pathlib import Path

MESSAGE = (
    "Good news: bug fixed. Bad news: I asked the model 40,000 times "
    "to confirm. The invoice says hi. Sorry."
)


def deliver(message: str) -> None:
    text = message.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("message must be 1-140 characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    deliver(MESSAGE)
