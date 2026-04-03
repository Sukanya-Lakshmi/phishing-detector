import re
import math
import tkinter as tk
from tkinter import messagebox

def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        toggle_btn.config(text="Hide")
    else:
        entry.config(show="*")
        toggle_btn.config(text="Show")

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
        issues.append("Add upper case letters")
    
    if re.search(r"[0-9]", password):
        pool += 10
    else:
        issues.append("add numbers")
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32
    else:
        issues.append("add special charecters")
    
    if length < 8:
        issues.append("At least 8 charecters required")
    
    #entropy
    entropy = length * math.log2(pool) if pool > 0 else 0

    #strength
    if entropy < 28:
        strength = "weak"
        color = "red"
        bar_width = 80
    elif entropy < 50:
        strength = "medium"
        color = "orange"
        bar_width = 160
    else:
        strength = "strong"
        color = "green"
        bar_width = 240
    
    #update strength text
    result_label.config(
        text=f"Strength: {strength}\nEntropy: {round(entropy, 2)} bits",
        fg=color
    )

    #update strength bar
    strength_canvas.delete("all")
    strength_canvas.create_rectangle(0,0, bar_width, 20, fill=color)

    #suggestions
    if issues:
        issues_text = "Suggestions:\n" + "\n".join("-" + issue for issue in issues)
        issues_label.config(text = issues_text)
    else:
        issues_label.config(text="Excellent password! 💪")
    
#main window
root = tk.Tk()
root.title("password Strength Checker")
root.geometry("420x420")
root.config(bg="#20232a")

#title
tk.Label(root, text="Password Strength Checker", bg="#20232a",
fg = "white", font=("Arial", 16, "bold")).pack(pady=15)

# Input Frame
frame = tk.Frame(root, bg="#20232a")
frame.pack()

tk.Label(frame, text="Enter Password:", bg="#20232a", fg="white",
         font=("Arial", 12)).grid(row=0, column=0, padx=5)

entry = tk.Entry(frame, width=25, font=("Arial", 12), show="*")
entry.grid(row=0, column=1, padx=5)

# Show/Hide button
toggle_btn = tk.Button(frame, text="Show", command=toggle_password,
                       bg="gray", fg="white", font=("Arial", 10))
toggle_btn.grid(row=0, column=2, padx=5)

toggle_btn.grid(row=0, column=2, padx=5)

#check button
tk.Button(root, text="Check strength", command=check_password,
bg="#61dafb", fg="black", font=("Arial", 12, "bold"),
width=20).pack(pady=15)

#strength result
result_label = tk.Label(root, text="", bg="#20232a",
fg="white", font=("Arial", 12))
result_label.pack(pady=10)

#strength meter(canvas)
strength_canvas = tk.Canvas(root, width=240, height=20, bg="white", highlightthickness=0)
strength_canvas.pack(pady=5)

#suggestions label
issues_label = tk.Label(root, text="", bg="#20232a",
fg="white", justify="left", font=("Arial", 11))
issues_label.pack(pady=10)

root.mainloop()