# The Houseplant's Complaint, One Line
import os

ENTRY_TEXT = "A week without water and I'm no longer green. I'm the color of your excuses."

def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
