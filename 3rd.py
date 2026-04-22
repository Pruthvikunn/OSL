import hashlib

# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Step 1: Register user
username = input("Create username: ")
password = input("Create password: ")

stored_username = username
stored_password = hash_password(password)  # store hashed password

print("\nUser registered successfully!\n")

# Step 2: Login
login_user = input("Enter username: ")
login_pass = input("Enter password: ")

# Hash the entered password
login_pass_hash = hash_password(login_pass)

# Step 3: Verify
if login_user == stored_username and login_pass_hash == stored_password:
    print("Login Successful ✅")
else:
    print("Invalid Credentials ❌")