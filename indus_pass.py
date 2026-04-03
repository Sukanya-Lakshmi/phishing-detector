import re

COMMON_PASSWORDS = [
    "password", "123456", "12345678", "qwerty", "abc123",
    "password123", "admin", "letmein"
]

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character")

    if password.lower() in COMMON_PASSWORDS:
        return "Very Weak Password", ["Password is too common"]

    if score <= 2:
        return "Weak Password", feedback
    elif score <= 4:
        return "Medium Password", feedback
    else:
        return "Strong Password", ["Your password is strong"]

def main():
    password = input("Enter your password: ")
    strength, suggestions = check_password_strength(password)

    print("\nPassword Strength:", strength)

    if suggestions:
        print("Suggestions:")
        for tip in suggestions:
            print("-", tip)

if __name__ == "__main__":
    main()
