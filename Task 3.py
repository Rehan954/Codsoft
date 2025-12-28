import random
import string

def generate_password(length):
    if length < 4:
        return "Password length should be at least 4 characters."

    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = string.punctuation

    # Ensure at least one character from each set
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special_chars)
    ]

    # Fill the rest of the password length
    all_chars = lowercase + uppercase + digits + special_chars
    password += [random.choice(all_chars) for _ in range(length - 4)]

    # Shuffle the password list to avoid predictable order
    random.shuffle(password)

    # Convert list to string
    return ''.join(password)

# User input
length = int(input("Enter the desired length of your password: "))
print("Generated Password:", generate_password(length))
