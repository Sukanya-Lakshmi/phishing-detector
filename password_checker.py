import re
import math

password = input("Enter your password: ")

length = len(password)

has_lower = re.search(r"[a-z]", password)
has_upper = re.search(r"[A-Z]", password)
has_digit = re.search(r"[0-9]", password)
has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

score = 0
issues = []
pool = 0

if length >= 8:
    score += 1
else:
    issues.append("password should be at least 8 characters long")

if has_lower:
    score +=1
    pool += 26
else:
    issues.append("add lower case letters")

if has_upper:
    score += 1
    pool += 26
else:
    issues.append("add upper case leters")

if has_digit:
    score +=1
    pool += 10
else:
    issues.append("add numbers")

if has_special:
    score += 1
    pool += 32
else:
    issues.append("add special charecters")

#Entropy calculation
if pool > 0:
    entropy = length * math.log2(pool)
else:
    entropy = 0

print("\n -----RESULTS-----")

print("entropy value=", entropy)

if entropy < 28:
    print("weak password ❌")
elif entropy < 50:
    print("medium password ⚠️")
else:
    print("strong password ✅")

#Suggestions
if issues:
    print("\nSuggestions to improve:")
    for issue in issues:
        print("--", issue)
else:
    print("Great! your password is strong 💪")