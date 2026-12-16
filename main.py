import os
from pathlib import Path

TEMPLATE = "Balance: ${balance}. At {time} you bought a ${price} inflatable hot tub for a balcony you do not have. We're as surprised as you'll be at sunrise."

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    text = TEMPLATE.format(balance="38.04", time="2:07 a.m.", price="212")
    assert len(text) < 180
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
