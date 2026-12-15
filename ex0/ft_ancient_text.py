import sys


av = sys.argv


if __name__ == "__main__":
    if len(av) < 2:
        print(f"Usage: {av[0]} <file>")
    else:
        print("=== Cyber Archives Recovery ===")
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
        except (OSError, UnicodeDecodeError) as e:
            print(f"Error opening file '{av[1]}':", e)
