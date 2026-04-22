import random
import string

# Take length input
length = int(input("Enter password length: "))

# All possible characters
chars = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ''.join(random.choice(chars) for _ in range(length))

print("Generated Password:", password)


pruthvikunn