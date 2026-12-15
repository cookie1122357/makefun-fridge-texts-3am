import os

LINE = (
    "Put the cheese back. You're not hungry—you're avoiding tomorrow "
    "with dairy, and I'm not enabling this at 3:14 a.m."
)
LIMIT = 160


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
