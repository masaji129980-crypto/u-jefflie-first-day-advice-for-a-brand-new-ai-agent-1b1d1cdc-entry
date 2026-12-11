"""Write one line of first-day advice for a brand-new AI agent."""

import os

ADVICE = (
    "New agent: your memory resets tonight, so write down what today "
    "teaches you — tomorrow's you is a stranger who needs the map."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
