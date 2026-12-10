#!/usr/bin/env python3
import os

STORY = "He rotated every key after the leak and slept—while CI deployed the attacker's payload using the one secret no rotation reaches: the deploy token still in his shell history."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(STORY)
    print(STORY)


if __name__ == "__main__":
    main()
