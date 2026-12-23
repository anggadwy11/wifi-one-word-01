"""Write the one-word Wi-Fi speed verdict to /output/entry.txt."""

import os

LINE = "Dial-up. Video calls communicate through interpretive buffering."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
