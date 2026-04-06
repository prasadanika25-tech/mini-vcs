import sys
from repo import init_repo

# Check if command is given
if len(sys.argv) < 2:
    print("Please enter a command")
else:
    command = sys.argv[1]

    if command == "init":
        init_repo()
    else:
        print("Unknown command")