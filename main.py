import os

LINE = "Day 3 update: the five-minute task is now 94% done, same as yesterday, but today I have charts proving it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
