import os
import shutil

# Store file using its hash
def store_object(filepath, file_hash):
    folder = ".vcs/objects"
    destination = os.path.join(folder, file_hash)

    # If file not already stored
    if not os.path.exists(destination):
        shutil.copy(filepath, destination)
        print("File stored successfully.")
    else:
        print("File already exists (no duplicate).")


# Get stored file path
def get_object(file_hash):
    return os.path.join(".vcs/objects", file_hash)


# Restore file from storage
def restore_object(file_hash, destination):
    source = get_object(file_hash)

    if os.path.exists(source):
        shutil.copy(source, destination)
        print("File restored successfully.")
    else:
        print("Error: File not found in storage.")