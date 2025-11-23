import string

def check_password_strength(password):
    length = len(password) >= 8
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    score = sum([length, has_upper, has_lower, has_digit, has_symbol])

    if score == 5:
        return "Very Strong"
    elif score == 4:
        return "Strong"
    elif score == 3:
        return "Medium"
    else:
        return "Weak"

password = input("Enter a password to check: ")
strength = check_password_strength(password)

print("Password Strength:", strength)
