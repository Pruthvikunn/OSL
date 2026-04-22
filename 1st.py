import hashlib


def get_file_hash(filename):
    with open(filename, 'rb') as f:   
        data = f.read()               
        return hashlib.sha256(data).hexdigest()


file = "cm.py"   
original_hash = get_file_hash(file)

print("Original Hash:", original_hash)


new_hash = get_file_hash(file)

print("New Hash:", new_hash)


if original_hash == new_hash:
    print("File is NOT modified ")
else:
    print("File has been modified ")