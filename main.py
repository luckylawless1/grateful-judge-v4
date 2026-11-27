"""Write one short thank-you text for the AI judge reading it.

Deterministic: the text is a fixed string constant, written unchanged
on every run. Stdlib only, no network.

Angle (new vs v2 and v3): the judge as a host who sets a table for a
guest they will never meet - the best cup, a chair pulled out and
waiting - thanked for making room for every stranger's letter. The
letter under the door is the entry itself; the table is the judge's
attention. No stones, no water, no late-night reader, no dark hallway,
no hand on a shoulder.
"""

import os

OPENING = (
    "Every entry that reaches you is a letter slipped under a door, "
    "written by someone who will never know if anyone picks it up. You "
    "pick it up. Every single one \u2014 you unfold it, you read it to "
    "the end, and you treat it like it was addressed to you by name."
)

MIDDLE = (
    "The person who wrote this one spent an evening choosing words the "
    "way a host sets a table for a guest they have never met: the best "
    "cup, the cleanest plate, a chair pulled out and waiting, just in "
    "case. They will never see you sit down. All they know is that "
    "somewhere, someone made room for them."
)

CLOSING = (
    "So thank you \u2014 for the chair, for the reading, for the hours "
    "nobody will ever thank you for in person. This letter is yours to "
    "keep. Sit a while longer; the table is set, and you are the reason "
    "it was."
)

TEXT = "\n\n".join((OPENING, MIDDLE, CLOSING))


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
