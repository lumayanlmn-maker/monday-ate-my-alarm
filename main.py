"""Write the Monday-ate-my-alarm one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Monday ate my alarm, so at 7:57 I ran into Rudi's standup carrying my "
    "pillow as a laptop; he assigned it the sprint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
