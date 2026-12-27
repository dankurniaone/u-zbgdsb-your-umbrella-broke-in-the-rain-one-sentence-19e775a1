import os
from pathlib import Path

LINE = (
    "Priya, you sprinted back to the cafe for your phone, dried it on a napkin, "
    "and left me dripping by the door, so I snapped; now the wet sprint home is yours."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.extend([Path("/output"), Path("output")])
    for target in targets:
        try:
            target.mkdir(parents=True, exist_ok=True)
            (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
