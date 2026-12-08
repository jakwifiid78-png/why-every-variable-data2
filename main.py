# Why Every Variable Is Now data2 — one-line entry: writes the entry line to /output/entry.txt.
import os

ENTRY = "I renamed every variable to data2 for security: an attacker reading the code can't tell which data2 holds the password, and since I also can't, the secret is now protected by two independent layers of ignorance."

def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
