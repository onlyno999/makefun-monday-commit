"""Entry for make.fun: The Monday Morning Commit Message.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.
Python 3, standard library only, no network.
"""

import os

LINE = "fix(prod): production fell over on Monday because Friday's deploy held its breath all weekend and finally exhaled"


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the line must be 1 to 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
