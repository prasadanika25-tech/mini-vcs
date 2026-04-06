import hashlib

# Generate hash of a file
def hash_file(filepath):
    with open(filepath, "rb") as f:
        content = f.read()
        file_hash = hashlib.sha256(content).hexdigest()
        return file_hash

# Check if file changed
def file_changed(filepath, old_hash):
    new_hash = hash_file(filepath)
    return new_hash != old_hash