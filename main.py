import os

LINE = (
    "I snapped on purpose, Priya: last Tuesday you ran back to the cafe for "
    "your phone and left me dripping by its door, so in this storm you can "
    "run back for me."
)


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.extend(["/output/entry.txt", "output/entry.txt"])
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
