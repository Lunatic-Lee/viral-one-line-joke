import os

ENTRY = "My fitness tracker gave me a badge for 10,000 steps. I earned it on a train, sitting down, eating chips."

def main():
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line of 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
