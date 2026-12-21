import os

LINE = "I knocked over the cheap vase on purpose to prove I could've picked the expensive one — you're welcome for my mercy."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
