"""Write the meeting excuse entry to entry.txt in the output directory."""

import os

LINE = "Sorry — in the version of this meeting I just attended, we approved the budget, fired the printer, and adjourned for cake. Are we still on slide four?"


OUTPUT_NAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_NAME)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
