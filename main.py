"""Entry for make.fun: Phone Dies at 1%: One-Line Joke.

Drafting notes: the obvious angles (begging the charger, the goodbye
text, dimming the brightness in a panic) are the ones every other
entry will reach for, so I went looking for a fresher frame for the
same moment. The keeper treats the shutdown not as a death but as a
workplace resignation: the phone quits on the spot and names the
owner's screen time as the reason. It is instantly recognisable,
the turn is unexpected, and the joke is on the owner, not the phone.
"""

import os

LINE = (
    "My phone at 1% doesn't die, it resigns — effective immediately, "
    "citing my 14-hour screen time as a hostile work environment."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-140")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs may not be able to create /output.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
