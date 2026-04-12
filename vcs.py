import sys
from repo import init_repo
from hashing import hash_file
from storage import store_object, restore_object
from version import add_version, get_history, get_version_hash

if len(sys.argv) < 2:
    print("Please enter a command")

else:
    command = sys.argv[1]

    if command == "init":
        init_repo()

    elif command == "commit":
        if len(sys.argv) < 3:
            print("Please provide file name")
        else:
            filename = sys.argv[2]

            file_hash = hash_file(filename)
            store_object(filename, file_hash)
            add_version(filename, file_hash)

            print(f"\nCommitted {filename} successfully.\n")

    elif command == "history":
        if len(sys.argv) < 3:
            print("Please provide file name")
        else:
            filename = sys.argv[2]
            history = get_history(filename)

            if not history:
                print("No history found.")
            else:
                print(f"\nHistory of {filename}:\n")
                for entry in history:
                    print(f"Version {entry['version']} → {entry['hash']}")

    elif command == "restore":
        if len(sys.argv) < 4:
            print("Usage: python vcs.py restore <file> <version>")
        else:
            filename = sys.argv[2]
            version = int(sys.argv[3])

            file_hash = get_version_hash(filename, version)

            if file_hash:
                restore_object(file_hash, filename)
                print(f"\n{filename} restored to version {version}.\n")
            else:
                print("Version not found")

    else:
        print("Unknown command")