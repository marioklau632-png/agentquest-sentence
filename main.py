"""Grow AgentQuest with one sentence.

This little script takes the approved one-liner for the
"One Sentence to Grow AgentQuest" bounty and drops it into
/output/entry.txt, exactly as the bounty expects it.
"""

# This script exists only to put the approved entry sentence into
# /output/entry.txt so the bounty checker can read it as-is.
from pathlib import Path

ENTRY_LINE = (
    "Give every badge a public 'streak duel': two holders bet their "
    "daily check-in streaks, the loser's badge dims for a day while "
    "the winner's glows \u2014 suddenly nobody wants to be the one "
    "who breaks the chain."
)

DESTINATION = Path("/output") / "entry.txt"


def publish_sentence() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish_sentence()
