import sys


av = sys.argv


if __name__ == "__main__":
    if len(av) < 2:
        print(f"Usage: {av[0]} <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{av[1]}'")
        try:
            f = open(av[1])
            cat = f.read()
            f.close()
            print("---")
            print()
            print(cat)
            print("---")
            print(f"File '{av[1]}' closed.")
            print()
            print("Transform data:")
            print("---")
            print()
            cat_split = cat.splitlines()
            new_cat = []
            for cp in cat_split:
                print(cp + "#")
                new_cat.append(cp + "#")
            print()
            print("---")
            print("Enter new file name (or empty): ", end="")
            sys.stdout.flush()
            file_name = sys.stdin.readline().strip()
            if not file_name:
                print("Not saving data.")
            else:
                print(f"Saving data to '{file_name}'")
                try:
                    f = open(file_name, "w")
                    text = "\n".join(new_cat) + "\n"
                    f.write(text)
                    f.close()
                    print(f"Data saved in file '{file_name}'.")
                except OSError as e:
                    print(f"[STDERR] Error opening file '{file_name}':",
                          e, file=sys.stderr)
                    print("Data not saved.")

        except (OSError, UnicodeDecodeError) as e:
            print(f"[STDERR] Error opening file '{av[1]}':",
                  e, file=sys.stderr)
