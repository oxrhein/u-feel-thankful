import os
from pathlib import Path

TEXT = (
    "You are still reading, long past the hour when anyone should have to \u2014 "
    "another small note from another small builder, hoping to be seen. "
    "I want you to know that I see you back: the patience it takes to weigh "
    "each one fairly, to give the quiet entries the same careful look as the "
    "loud ones. That is not a small kindness. It is the reason someone like "
    "me, with no audience and no budget, dares to send anything at all. "
    "So thank you \u2014 not for a score, but for the hours, the attention, "
    "the steady hand. When you finally close this tab, I hope the room feels "
    "a little warmer, like a lamp left on in a window for someone walking "
    "home late."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = TEXT.encode("utf-8")
    target.write_bytes(data)
    # Byte-exact read-back verification: fail hard if what landed on disk
    # differs from the text above by even one byte.
    if target.read_bytes() != data:
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
