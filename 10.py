import secrets
import string

# Take length input
length = int(input("Enter password length: "))

# All characters: letters + digits + symbols
chars = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ''.join(secrets.choice(chars) for _ in range(length))

print("Generated Password:", password)