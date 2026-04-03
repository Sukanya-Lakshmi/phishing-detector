import re
def check_password(p):
    s=0
    if len(p) >=8:
        s+=1
    if re.search(r"[A-Z]", p):
        s+=1
    if re.search(r"[a-z]", p):
        s+=1
    if re.search(r"[0-9]", p):
        s+=1
    if re.search(r"[!@#$%^&*()\"<>?,.|:]", p):
        s+=1
    if s<=2:
        return "weak password"
    elif s<=4:
        return "medium passwword"
    else:
        return "strong password"
password=input("Enter your password:")
print(check_password(password))
