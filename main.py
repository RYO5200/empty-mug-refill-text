# Empty Mug, 3 PM: The Refill Text — a tiny program that writes the
# one text an empty desk mug would send its owner begging a refill.
# Angle: the mug has leverage. It has sat beside the keyboard all
# day, witnessed the muted-meeting nodding, and knows what was said
# about the office decaf — blackmail, but make it ceramic.
import os

LINE = (
    "3:04pm. Your mug, empty since 9. I watched you nod, muted, "
    "through that meeting — refill me or I tell the kettle what "
    "you called its decaf."
)


def main() -> None:
    # Gate guard: UTF-8 text of 1 to 159 characters, not only white
    # space, written to /output/entry.txt. Also keep it one text
    # message: a single line, clean, with the 3pm refill plea in it.
    assert "\n" not in LINE and 1 <= len(LINE) <= 159, len(LINE)
    assert LINE.strip() == LINE and LINE.strip(), LINE
    assert "3:04pm" in LINE and "refill me" in LINE, LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
