"""A text from the account itself, sent at 2:13 a.m."""

import os

PARTS = [
    "2:13 a.m.: $89 for a duck lamp?",
    "I moved your rent money into witness protection",
    "and left you $41.36 and your choices.",
]


def compose_text() -> str:
    return " ".join(PARTS)


if __name__ == "__main__":
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(compose_text() + "\n")
