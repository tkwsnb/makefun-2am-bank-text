from pathlib import Path

ALERT_SENTENCE = (
    "2:14 AM alert: you just bought a $189 karaoke machine and a fondue set."
)
CHECK_IN_SENTENCE = (
    "I am your bank account, and even I am asking if you are okay."
)
TEXT = " ".join((ALERT_SENTENCE, CHECK_IN_SENTENCE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
