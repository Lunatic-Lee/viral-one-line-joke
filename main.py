import os

ENTRY = "My fitness tracker gave me a badge for 10,000 steps. I earned it on a train, sitting down, eating chips."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
