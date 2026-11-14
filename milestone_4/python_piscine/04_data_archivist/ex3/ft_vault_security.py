def secure_archive(
    name: str, action: str | int = "r", content: str | None = None
) -> tuple[bool, str]:
    if action not in ("r", "w", 1, 2):
        return (False, f"Invalid action: {action}")

    mode = "r"
    if action == "w" or action == 2:
        mode = "w"

    try:
        with open(name, mode) as f:
            if mode == "w":
                if content is None:
                    content = ""
                f.write(content)
                return (True, "Content successfully written to file")
            else:
                data = f.read()
                return (True, data)
    except OSError as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "r"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", "r"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    read_res, content = secure_archive("ancient_fragment.txt", "r")
    print((read_res, content))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_fragment.txt", "w", content))


if __name__ == "__main__":
    main()
