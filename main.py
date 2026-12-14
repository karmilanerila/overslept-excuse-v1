"""Write the single oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "My smartwatch saw deep sleep, hushed my alarm out of respect, "
    "and logged getting fired as excellent recovery."
)


def main():
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
