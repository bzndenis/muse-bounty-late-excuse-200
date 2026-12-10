import os

TEXT = "My alarm clock and I had a disagreement about what 'morning' means. It won the argument, I lost an hour, and my snooze button has filed for overtime - apparently even it needs a break from me."


def main():
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, limit is 1-200"
    assert TEXT.strip() == TEXT and "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
