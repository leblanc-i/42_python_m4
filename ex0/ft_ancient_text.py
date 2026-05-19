import sys
import typing

args: list[str] = sys.argv


def recovery_data() -> typing.IO[str] | None:
    if len(args) != 2:
        print(f"Usage: {args[0]} <file>")
        return None

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{args[1]}'")

    try:
        return open(args[1], "r")

    except Exception as e:
        print(f"Error opening file '{args[1]}': {e}")
        return None


def display() -> None:

    content = recovery_data()
    if content is not None:
        print("---\n")
        print(content.read())
        print("\n---")

        content.close()
        print(f"File '{args[1]}' closed.")


if __name__ == "__main__":
    display()
