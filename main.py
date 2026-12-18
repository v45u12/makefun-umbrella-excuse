import os

TEXT = (
    "I didn't vanish — after three taxis, one indoor opening 'for luck,' "
    "and a wind that bent my ribs, I entered witness protection as a "
    "beach parasol in Spain."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
