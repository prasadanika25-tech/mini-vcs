import json
import os

INDEX_FILE = ".vcs/index.json"

def load_index():
    if not os.path.exists(INDEX_FILE):
        return {}
    
    with open(INDEX_FILE, "r") as f:
        return json.load(f)

def save_index(data):
    with open(INDEX_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_version(filename, file_hash):
    data = load_index()

    if filename not in data:
        data[filename] = []

    version_no = len(data[filename]) + 1

    entry = {
        "version": version_no,
        "hash": file_hash
    }

    data[filename].append(entry)
    save_index(data)

    print(f"Version {version_no} saved.")

def get_history(filename):
    data = load_index()
    return data.get(filename, [])

def get_version_hash(filename, version):
    history = get_history(filename)

    for entry in history:
        if entry["version"] == version:
            return entry["hash"]
    
    return None