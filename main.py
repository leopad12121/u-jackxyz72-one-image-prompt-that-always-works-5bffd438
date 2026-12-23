"""Entry for make.fun's "One Image Prompt That Always Works".

The gate takes the whole entry.txt at 1-140 characters, so the two lines
below are the entire entry: line 1 is a reusable image prompt with a
[subject] slot, line 2 names the one concrete detail it forces. Every
clause is a thing a model can draw — angle, light, material, air — and no
characters are spent on generic quality words. The mug steams "nearby", not
at an elbow, so the same prompt can be pointed at a person, a dog, a still
life or a shop counter and still produce a believable picture.
"""

import os
from pathlib import Path

PROMPT = (
    "[subject] from slightly above, morning window light, scuffed wood, "
    "dust motes, a chipped enamel mug steaming nearby"
)
DETAIL = "a chipped enamel mug"
ENTRY = PROMPT + "\n" + DETAIL


def output_dir() -> Path:
    """Where the grader collects the entry text."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-140")
    if ENTRY.count("\n") != 1 or DETAIL not in PROMPT:
        raise SystemExit("entry must be two lines, detail forced by line 1")
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
