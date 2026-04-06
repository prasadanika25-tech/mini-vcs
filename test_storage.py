from hashing import hash_file
from storage import store_object, restore_object

file = "test.txt"

# Step 1: get hash
h = hash_file(file)

# Step 2: store file
store_object(file, h)

# Step 3: restore into new file
restore_object(h, "restored.txt")

print("Done. Check restored.txt")