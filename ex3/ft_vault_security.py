def secure_archive(
        file_name: str,
        action: str = "read",
        value: str = ""
        ) -> tuple[bool, str]:
    if action == "read":
        try:
            with open(file_name) as f:
                content = f.read()
                return (True, content)
        except OSError as e:
            return (False, f"{e}")
    elif action == "write":
        try:
            with open(file_name, "w") as f:
                f.write(value)
                return (True, "Content successfully written to file")
        except OSError as e:
            return (False, f"{e}")
    else:
        return (False, "invalid arg")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print()
    print(f"Using '{secure_archive.__name__}' "
          "to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()
    print(f"Using '{secure_archive.__name__}' "
          "to read from an inaccessible file:")
    print(secure_archive("secret.txt"))
    print()
    print(f"Using '{secure_archive.__name__}' "
          "to read from a regular file:")
    print(secure_archive("ancient_fragment.txt"))
    print()
    succ, data = secure_archive("ancient_fragment.txt")
    if succ:
        print(f"Using '{secure_archive.__name__}' "
              "to write previous content to a new file:")
        print(secure_archive("out.txt", "write", data))
    else:
        print(data)
