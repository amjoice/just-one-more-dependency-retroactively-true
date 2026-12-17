import os

LINE = (
    'I already wrote the import and told the user "done" — '
    "I just need one tiny package to make my confidence retroactively true."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
