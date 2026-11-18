"""Day 7: Text-file creation, writing, reading, appending, and file checks."""

from pathlib import Path

FILE_PATH = Path("day7_sample.txt")


def main():
    # Write mode creates the file or replaces its previous contents.
    with FILE_PATH.open("w", encoding="utf-8") as file:
        file.write("Python File Handling\n")
        file.write("This is the second line.\n")

    print("File created and written.")

    # Read the complete file.
    with FILE_PATH.open("r", encoding="utf-8") as file:
        print("\nComplete file:")
        print(file.read())

    # Append mode preserves existing contents.
    with FILE_PATH.open("a", encoding="utf-8") as file:
        file.write("This line was appended.\n")

    # Read line by line.
    print("File line by line:")
    with FILE_PATH.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            print(f"{line_number}: {line.rstrip()}")

    # Count words.
    content = FILE_PATH.read_text(encoding="utf-8")
    print("Word count:", len(content.split()))
    print("File exists:", FILE_PATH.exists())


if __name__ == "__main__":
    main()
