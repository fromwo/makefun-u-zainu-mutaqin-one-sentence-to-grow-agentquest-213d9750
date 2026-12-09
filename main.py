"""Write one growth idea for AgentQuest to /output/entry.txt.

Deterministic: the output is a fixed string, with no network, no
environment input, no time or randomness involved.
"""

from pathlib import Path

# The grader's gate: 1 to 240 UTF-8 characters, not only whitespace.
MAX_CHARS = 240

SENTENCE = (
    "Give every user who checks in seven days in a row a limited-time badge "
    "that can only be minted during that streak week, so the streak itself "
    "becomes the reason to return daily and mint."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
