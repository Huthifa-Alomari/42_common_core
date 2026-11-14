import sys


def main() -> None:
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: ft_stream_management.py <file>\n")
        sys.stderr.flush()
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        f = open(filename, "r")
        try:
            content = f.read()
            print("---")
            print(content, end="" if content.endswith("\n") else "\n")
            print("---")
        finally:
            f.close()
        print(f"File '{filename}' closed.")

        print("Transform data:")
        lines = content.splitlines(keepends=True)
        transformed_lines = []
        for line in lines:
            if line.endswith("\n"):
                transformed_lines.append(line[:-1] + "#\n")
            else:
                transformed_lines.append(line + "#")
        transformed_content = "".join(transformed_lines)
        print("---")
        print(
            transformed_content,
            end="" if transformed_content.endswith("\n") else "\n",
        )
        print("---")

        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()

        line_in = sys.stdin.readline()
        if not line_in:
            print("Not saving data.")
            return
        new_filename = line_in.strip()

        if not new_filename:
            print("Not saving data.")
            return

        print(f"Saving data to '{new_filename}'")
        try:
            out_f = open(new_filename, "w")
            try:
                out_f.write(transformed_content)
            finally:
                out_f.close()
            print(f"Data saved in file '{new_filename}'.")
        except OSError as e:
            sys.stderr.write(
                f"[STDERR] Error opening file '{new_filename}': {e}\n"
            )
            sys.stderr.flush()
            print("Data not saved.")

    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        sys.stderr.flush()


if __name__ == "__main__":
    main()
