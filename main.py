import os


# The last percent and the freed socket make the charging panic concrete.
# Removing the light creates the problem the dying phone tries to solve.
# Ending on the socket lets the small, familiar mistake deliver the joke.
TEXT = "At 1%, I unplugged the lamp to save my phone. It died helping me find the socket."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry:
        entry.write(TEXT + "\n")


if __name__ == "__main__":
    main()
