"""One-sentence excuse from an umbrella that snapped in a storm.

Tournament notes (r3 targeted fix, same Priya cafe-phone mechanism):
- dignity/interview version: stakes added, but the ending explains itself.
- resignation-letter version: neat image, a little pleased with itself.
- only-one-of-us-gets-rescued version: strong mirror, slightly abstract.
- remembered-I-existed version: clean confession, softer final word.
- looked-back version: warm, risks reading gentle.
- afterthought version: sharp, but the last clause floats.
- could-not-ring version: the phone ritual comes back as a test Priya
  has to pass, so the payback springs from the setup instead of being
  announced. That one wins pairwise against the r2 napkin beat, where
  the evidence object decorated the ending without raising the stakes.
"""

import os

ENTRY = (
    "Priya, you left me dripping by the café door when you ran back for "
    "your phone, so I snapped in the storm to see if you'd run back for "
    "something that couldn't ring."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])
    for folder in targets:
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
