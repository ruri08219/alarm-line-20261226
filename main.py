import os

LINE = (
    "Nine more minutes — I'll skip the shower, eat toast standing up, "
    "and still catch the 7:40. The math works. It always works."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
