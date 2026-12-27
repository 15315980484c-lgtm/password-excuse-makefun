"""Forgot Your Password Again: The One-Line Excuse entry."""

LINE = (
    "I changed it after my 3rd coffee, wrote it on a sticky note, "
    "then cleaned my desk \u2014 now I'm locked out by my own productivity."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
