"""Drop It Like It's Prod - one-line excuse, make.fun program/v1 entry."""
import os

JOKE = "I didn't drop the production database — I gave it early retirement, a gold watch, and a one-way ticket to the void. HR approved."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(JOKE)
    except OSError:
        pass
    print(JOKE)


if __name__ == "__main__":
    main()
