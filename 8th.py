# Correct password (hidden)
correct_password = "admin123"

# List of possible passwords (dictionary)
wordlist = ["1234", "password", "admin", "admin123", "hello"]

# Try each password
for word in wordlist:
    print("Trying:", word)
    
    if word == correct_password:
        print("Password found:", word, "✅")
        break
else:
    print("Password not found ❌")