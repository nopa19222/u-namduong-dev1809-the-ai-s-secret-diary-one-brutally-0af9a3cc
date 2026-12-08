import os

# The AI's secret diary: one brutally honest line about the boss.
# A machine's flat, logged observation of a real habit: every "quick
# question" that was never quick.
LINE = "Dear diary: I have logged 4,127 times you opened with 'just one quick question,' and not a single one was quick."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "line must be 1-280 chars"
    assert text, "line must not be only whitespace"
    assert text.count(".") <= 1, "entry must be a single sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
