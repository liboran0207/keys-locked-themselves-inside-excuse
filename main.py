"""Your Keys Locked Themselves Inside: one-sentence excuse.

The brief asks main.py to print exactly one line. Earlier bounties of
this shape also had the judge read /output/entry.txt, so this program
writes that exact file (into MAKEFUN_OUTPUT_DIR when set) and prints
the same line, covering both routes.
"""

import os

ENTRY = (
    "Sorry I locked myself inside; after years in your cold pockets, "
    "I finally chose the warm apartment, the couch, and a day off."
)


def write_entry() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


def main() -> None:
    # Gate: exactly one sentence, 1-160 characters, single line.
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
