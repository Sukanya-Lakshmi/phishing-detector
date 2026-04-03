import re
import math
import tkinter as tk
from tkinter import messagebox

def check_password():
    password = entry.get()

    if not password:
        messagebox.showwarning("Warning", "Please enter a password")
        return
    
    length = len(password)
    pool = 0
    issues = []

    if re.search(r"[a-z]", password):
        pool += 26
    else:
        issues.append("Add lower case letters")
    
    if re.search(r"[A-Z]", password):
        pool += 26
    else:
        issues.append("add upper case letters")
    
    if re.search(r"[0-9]", password):
        pool += 10
    else:
        issues.append("add numbers")
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32
    else:
        issues.append("add special characters")
    
    if length < 8:
        issues.append("at least 8 characters required")

    #entropy calculation
    entropy = length * math.log2(pool) if pool > 0 else 0

    #strength
    if entropy <28:
        strength = "weak ❌"
    elif entropy < 50:
        strength = "medium ⚠️"
    else: 
        strength = "strong ✅"
    
    result_text = f"strength: {strength}\nEntropy: {round(entropy,2)} bits\n"

    if issues:
        result_text += "\nSuggestions:\n" + "\n".join(issues)
    else:
        result_text += "\nExcellent password 💪"
    
    result_label.config(text=result_text)

#GUI window
root = tk.Tk()
root.title("Password Strength Cheker")
root.geometry("400x300")

#input
tk.Label(root, text="Enter password:", font=("Arial", 12)).pack(pady=10)
entry = tk.Entry(root, width=30, show="*")
entry.pack()

#button
tk.Button(root, text="Check Strength", command=check_password).pack(pady=10)

#result
result_label = tk.Label(root, text="", justify="left", font=("Arial",10))
result_label.pack(pady=10)

#run app
root.mainloop()