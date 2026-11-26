"""One Line, One Laugh entry.

Writes one original funny line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``). Python 3.13 standard library only; no network,
no randomness, deterministic output.

The line: my smoke alarm is the only honest food critic I have. The
setup is everyday and plain; the punchline lands on the last few words,
turning a household annoyance into a review of my cooking. First draft
said the same thing in one long sentence ("which is fair - it's the only
honest review my food has ever gotten"); splitting it into two sentences
with a deadpan "Fair enough" beat and swapping "food" for "cooking" lands
the punchline faster and ties the review back to the act of cooking.
"""

import os

LINE = (
    "My smoke alarm goes off every time I cook. "
    "Fair enough \u2014 it\u2019s the only honest review my cooking has ever gotten."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
