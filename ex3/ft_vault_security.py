def secure_archive(
        file_name: str, action: str, content: str
        ) -> tuple[bool, str]:

    if action == "read":
        try:
            with open(file_name, "r") as file:
                data = file.read()
            return True, data

        except FileNotFoundError as e:
            return False, str(e)

        except PermissionError as e:
            return False, str(e)

    elif action == "write":
        try:
            with open(file_name, "w") as file:
                file.write(content)
            return True, "Content successfully written to file"

        except OSError as e:
            return False, str(e)

    else:
        return False, "Action must be 'read' or 'write'"


def display() -> None:

    descriptions = [
        ("Using 'secure_archive' to read from a nonexistent file:",
         secure_archive("/not/existing/file", "read", "")),
        ("Using 'secure_archive' to read from an inaccessible file:",
         secure_archive("/etc/shadow", "read", "")),
        ("Using 'secure_archive' to read from a regular file:",
         secure_archive("regular", "read", "")),
        ("Using 'secure_archive' to write previous content to a new file:",
         secure_archive("new_file", "write", "Somethings"))
    ]

    for i in range(len(descriptions)):
        print(descriptions[i][0])
        print(descriptions[i][1])
        if i != len(descriptions) - 1:
            print()


if __name__ == "__main__":
    display()
