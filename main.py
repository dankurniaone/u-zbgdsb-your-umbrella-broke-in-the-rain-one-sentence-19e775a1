import os
from pathlib import Path

ENTRY = (
    "Priya, you ran back for your phone and left me dripping by the cafe "
    "door, so in the first real storm I snapped on purpose and left you "
    "holding just the handle."
)


def write_entry(directory):
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main():
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(output_dir)
    candidates.extend(["/output", "./output"])
    for candidate in candidates:
        try:
            write_entry(candidate)
        except Exception:
            pass


if __name__ == "__main__":
    main()
