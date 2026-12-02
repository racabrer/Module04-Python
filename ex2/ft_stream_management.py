import sys


def transform_data(content: str) -> str:
    lines = content.splitlines()
    new_lines = []
    for line in lines:
        new_lines.append(line + "#")
    result = "\n".join(new_lines)
    return result + "\n"


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        file = open(sys.argv[1])
        try:
            content = file.read()
            print("---")
            print()
            print(content)
            print("---")
        finally:
            file.close()
        print(f"File '{sys.argv[1]}' closed.")
    except (OSError, UnicodeDecodeError) as e:
        print(f"[STDERR] Error opening file '{sys.argv[1]}': {e}",
              file=sys.stderr)
        return
    new_content = transform_data(content)
    print()
    print("Transform data:")
    print("---")
    print()
    print(new_content)
    print("---")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_filename = sys.stdin.readline().strip()
    if new_filename == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_filename}'")
    try:
        new_file = open(new_filename, "w")
        try:
            new_file.write(new_content)
        finally:
            new_file.close()
        print(f"Data saved in file '{new_filename}'.")
    except (OSError, UnicodeError) as e:
        print(f"[STDERR] Error opening file '{new_filename}': {e}",
              file=sys.stderr)
        print("Data not saved.")


if __name__ == "__main__":
    main()
