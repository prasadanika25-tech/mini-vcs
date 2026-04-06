import os
import json

# Check if repository already exists
def check_repo():
    return os.path.exists(".vcs")

# Create repository structure
def create_repo_structure():
    if not os.path.exists(".vcs"):
        os.mkdir(".vcs")
        os.mkdir(".vcs/objects")

        # create empty index.json
        with open(".vcs/index.json", "w") as f:
            json.dump({}, f)

        print("Repository initialized successfully.")
    else:
        print("Repository already exists.")

# Main init function
def init_repo():
    if check_repo():
        print("Repo already initialized.")
    else:
        create_repo_structure()