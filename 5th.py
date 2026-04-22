# Predefined users
admin_username = "admin"
admin_password = "1234"

user_username = "user"
user_password = "1111"

# Login
username = input("Enter username: ")
password = input("Enter password: ")

# Check role
if username == admin_username and password == admin_password:
    print("\nLogin Successful as ADMIN ✅")
    
    # Admin Menu
    print("Admin Menu:")
    print("1. View Users")
    print("2. Delete User")
    print("3. Logout")

elif username == user_username and password == user_password:
    print("\nLogin Successful as USER ✅")
    
    # User Menu
    print("User Menu:")
    print("1. View Profile")
    print("2. Change Password")
    print("3. Logout")

else:
    print("Invalid Login ❌")