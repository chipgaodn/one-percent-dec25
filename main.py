import os

LINE = "One percent left. Final words, spent wisely: that unsent 'haha yeah' to your ex dies with me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
