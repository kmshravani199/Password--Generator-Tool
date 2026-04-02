import random
import string

def generate_password(length):
    # Define character sets
    letters = string.ascii_letters      # a-z, A-Z
    digits = string.digits              # 0-9
    special = string.punctuation        # special characters

    # Combine all characters
    all_characters = letters + digits + special

    # Generate password
    password = ''.join(random.choice(all_characters) for _ in range(length))
    
    return password

# Ask user for password length
try:
    length = int(input("Enter password length: "))
    
    if length <= 0:
        print("Please enter a positive number.")
    else:
        password = generate_password(length)
        print("Generated Password:", password)

except ValueError:
    print("Invalid input! Please enter a number.")