import hashlib


text = input("Enter text: ")


data = text.encode()


md5_hash = hashlib.md5(data).hexdigest()
sha1_hash = hashlib.sha1(data).hexdigest()
sha256_hash = hashlib.sha256(data).hexdigest()

print("MD5 Hash:    ", md5_hash)
print("SHA-1 Hash:  ", sha1_hash)
print("SHA-256 Hash:", sha256_hash)