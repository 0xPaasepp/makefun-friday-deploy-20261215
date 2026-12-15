"""One Line, Real Pain: Deploying on a Friday.

Writes one single funny line about deploying code on a Friday to
/output/entry.txt and prints it to stdout.

The joke: "rollback plan" sounds like engineering until it turns
out to be one person in pajamas at 3 a.m., treating the logs like
a ransom note. Two specific times carry it; no stock phrasing.
"""

import os

LINE = (
    "I deployed Friday at 4:59; the rollback plan was me in pajamas "
    "at 3 a.m., reading logs like a ransom note."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print(text)


if __name__ == "__main__":
    main()
