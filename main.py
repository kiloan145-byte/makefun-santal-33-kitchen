"""Santal 33 at the Kitchen Table: a beginner's perfume recipe (make.fun entry).

Rebuild angle: sandalwood actually leads (7.0 g of a 17.0 g fragrance load),
every one of the eight brief notes is labelled with neat grams that sum to a
100.0 g batch, and the steps are one-pass beginner steps - weigh in order
with taring, dissolve ambroxan without ever heating alcohol, cure 4 weeks,
patch-test for 24 hours. No diluted 10%-in-DPG ingredients to confuse the
proportions, no off-brief bergamot or Iso E Super padding, and a scent
architecture line (cardamom sparkle, sandalwood lead, iris-violet middle,
leather-papyrus-cedar base) so the proportions read as the notes.

Writes the judged text to $MAKEFUN_OUTPUT_DIR/entry.txt, default /output.
"""

import os

ENTRY = """Santal 33 at the Kitchen Table - beginner recipe, 100.0 g
You need: 0.1 g scale, glass jar, spray bottle.
Weigh in order, taring between each:
Perfumer's alcohol 83.0 g
Ambroxan 1.5 g (ambrox)
Sandalwood oil 7.0 g
Atlas cedarwood oil 2.5 g (cedar)
Cypriol oil 1.0 g (papyrus)
Leather accord 1.3 g (leather)
Iris accord, ionone-based 2.0 g (iris)
Violet accord 1.0 g (violet)
Green cardamom oil 0.7 g
Total 100.0 g (17% fragrance): cardamom sparkle, creamy sandalwood leads, powdery iris-violet middle, dry leather-papyrus-cedar base.
Method: swirl ambroxan in alcohol until dissolved (never heat alcohol); crystals left, rest overnight and swirl again. Add rest in order, cap, shake 2 minutes.
Maceration/cure: label and date it; sealed, cool and dark 4 weeks, shake daily in week 1. Pour into spray bottle, leaving sediment, rest 48 hours.
Patch test first: spray once on inner elbow, wait 24 hours; do not use if red, itchy or burning. Keep from eyes, broken skin, children and flames.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
