import os

ENTRY = "My alarm and I are in a committed relationship, and 'nine more minutes' is our love language."


def main():
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
