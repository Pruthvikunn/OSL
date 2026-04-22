import hashlib
import os

# Function to hash password with salt
def hash_password(password, salt):
    return hashlib.sha256(salt + password.encode()).hexdigest()

# -------- Registration --------
password = input("Create password: ")

salt = os.urandom(16)  # generate random salt
stored_hash = hash_password(password, salt)

print("\nUser registered!\n")

# -------- Login --------
login_password = input("Enter password: ")

login_hash = hash_password(login_password, salt)

# -------- Verification --------
if login_hash == stored_hash:
    print("Login Successful ✅")
else:
    print("Wrong Password ❌")