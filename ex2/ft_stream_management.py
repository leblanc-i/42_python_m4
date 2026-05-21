import sys
import typing


def recovery_data() -> typing.IO[str] | None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>", file=sys.stderr)
        return None

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")

    try:
        return open(sys.argv[1], "r")

    except Exception as e:
        print(
            f"[STDERR] Error opening file '{sys.argv[1]}': {e}",
            file=sys.stderr
        )
        print("Data not saved.")
        return None


def transform_data(data: str) -> str:
    new_content: str = ""

    for char in data:
        if char == "\n":
            new_content += "#\n"
        else:
            new_content += char

    if data and data[-1] != "\n":
        new_content += "#"
    return new_content


def save_data(data: str) -> None:
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_filename: str = sys.stdin.readline().strip()

    if len(new_filename) == 0:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")

    try:
        file: typing.IO[str] = open(new_filename, "w")
        file.write(data)
        file.close()
        print(f"Data saved in file '{new_filename}'.")

    except Exception as e:
        print(
            f"[STDERR] Error saving file '{new_filename}': {e}",
            file=sys.stderr
        )
        print("Data not saved.", file=sys.stderr)
        return


def display() -> None:
    file: typing.IO[str] | None = recovery_data()

    if file is None:
        return

    content = file.read()

    print("---")
    print()
    print(content, end="")
    print()
    print("---")

    file.close()
    print(f"File '{sys.argv[1]}' closed.")
    print()

    print("Transform data:")
    print("---")
    print()

    new_content: str = transform_data(content)
    print(new_content, end="")
    print()
    print("---")

    save_data(new_content)


if __name__ == "__main__":
    display()
