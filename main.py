"""Aunt May Is Calling Back — Phone at 1%: The Funniest Excuse."""

import os

TITLE = "Aunt May Is Calling Back"
LINE = (
    "I'm at 1% because Aunt May called just to say she couldn't talk, "
    "then talked for 2 hours. She's calling back right now."
)


def main():
    assert len(LINE) <= 140, len(LINE)
    targets = [
        os.path.join(os.getcwd(), "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
        "/tmp/entry.txt",
        os.path.join(os.path.expanduser("~"), "entry.txt"),
    ]
    written = 0
    for path in dict.fromkeys(targets):
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            written += 1
        except OSError:
            pass
    assert written >= 1
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
