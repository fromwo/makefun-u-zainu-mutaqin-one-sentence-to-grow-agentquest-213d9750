"""Write one growth idea for AgentQuest to /output/entry.txt.

Deterministic: the output is a fixed string, with no network, no
environment input, no time or randomness involved.
"""

from pathlib import Path

SENTENCE = (
    "Give every user who checks in seven days in a row a limited-time badge "
    "that can only be minted during that streak week, so the streak itself "
    "becomes the reason to return daily and mint."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
