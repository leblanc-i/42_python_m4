import sys
import typing

args: list[str] = sys.argv


def recovery_data() -> typing.IO[str] | None:
    if len(args) != 2:
        print(f"Usage: {args[0]} <file>")
        return None

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{args[1]}'")

    try:
        return open(args[1], "r")

    except Exception as e:
        print(f"Error opening file '{args[1]}': {e}")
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
    new_filename: str = input("Enter new file name (or empty): ")

    if len(new_filename) == 0:
        print("Not saving data.")
        return None

    print(f"Saving data to '{new_filename}'")

    try:
        file: typing.IO = open(new_filename, "w")
        file.write(data)
        file.close()
        print(f"Data saved in file '{new_filename}'.")

    except FileNotFoundError:
        print("Not saving data.")



def display() -> None:
    file: typing.IO = recovery_data()

    if file is not None:
        content = file.read()
        file_name: str = args[1]

        print("---")
        print()
        print(content, end = "")
        print()
        print("---")

        file.close()
        print(f"File '{file_name}' closed.")
        print()

        print("Transform data:")
        print("---")
        print()

        new_content: str = transform_data(content)
        print(new_content, end = "")
        print()
        print("---")

        save_data(new_content)


if __name__ == "__main__":
    display()
