"""Generate the original one-page English PDF used in the quick start."""

from pathlib import Path

import pymupdf


def main():
    output = Path(__file__).with_name("sample.pdf")
    if output.exists():
        print(f"Already exists: {output}")
        return

    with pymupdf.open() as document:
        page = document.new_page(width=480, height=400)
        page.insert_text((40, 65), "Finding a chair in a new room", fontsize=19)
        page.insert_text((40, 120), "Observation and action", fontsize=13)
        page.insert_textbox(
            (40, 140, 435, 260),
            "A robot enters a room for the first time. Its goal is to find a chair. "
            "At each step, the robot records a color image and a depth image. "
            "It uses these observations to update a map and choose its next action.",
            fontsize=11,
            lineheight=1.5,
        )
        document.save(output)
    print(output)


if __name__ == "__main__":
    main()
