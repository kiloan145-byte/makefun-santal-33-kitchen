"""Santal 33 at the Kitchen Table: a beginner's perfume recipe (make.fun entry).

Writes the judged text to $MAKEFUN_OUTPUT_DIR/entry.txt, default /output.
"""

import os

ENTRY = """Santal 33 at the Kitchen Table - beginner recipe, 100.0 g batch
Weigh into a glass jar (0.1 g scale):
Perfumer's alcohol 82.0 g; Australian sandalwood oil 5.0 g; Iso E Super 3.0 g; Atlas cedarwood oil 2.0 g (cedar); alpha-isomethyl ionone 1.5 g (violet-iris); ambroxan 1.4 g (ambrox); iris butter 10% in DPG 1.2 g (iris); bergamot FCF 1.0 g; cardamom oil 0.8 g; cypriol oil 0.8 g (papyrus); Suederal LT 0.7 g (leather); violet leaf absolute 10% in DPG 0.6 g (violet).
Total 100.0 g (18% fragrance): sandalwood-led, soft iris, dry leather-cedar base.
Method: stir ambroxan into the alcohol in a warm (not hot) water bath until dissolved. Add the rest, woods first, cardamom/bergamot last; cap, shake 1 minute.
Maceration/cure: seal cool and dark for 4 weeks, shaking daily in week one. Chill 24 h, coffee-filter into a spray bottle, rest 2 days.
Safety: patch-test first: spray a little on the inner elbow, wait 24-48 h, do not use if skin reddens/itches. Keep from eyes, broken skin, flames.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
