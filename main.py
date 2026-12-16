import os

PURCHASE = "a $612 karaoke machine"
WHEN = "2:04 a.m."
BALANCE = "$38.17"


def text_message():
    opening = f"You bought {PURCHASE} at {WHEN},"
    twist = "so I've officially promoted myself from bank account to bandmate;"
    tail = f"balance {BALANCE}, rehearsal is entirely your problem."
    return " ".join([opening, twist, tail])


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text_message() + "\n")


if __name__ == "__main__":
    main()
