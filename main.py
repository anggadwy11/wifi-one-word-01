"""Write the one-word Wi-Fi speed verdict to /output/entry.txt."""

import os

# One word for the speed, then a six-word note: the joke is that the
# call has slowed past speech into mime.
LINE = "Dial-up. Video calls communicate through interpretive buffering."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
