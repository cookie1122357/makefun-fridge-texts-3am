import os

LINE = (
    "Put the cheese back. You're not hungry—you're avoiding tomorrow "
    "with dairy, and I'm not enabling this at 3:14 a.m."
)
LIMIT = 160


def main():
    line = LINE.strip()
    words = len(line.split())
    assert 1 <= len(line) <= LIMIT and "\n" not in line and words >= 5
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
