import tkinter as tk
import pyotp

# 🔐 PASTE YOUR SECRET KEY HERE
SECRET = "EXIBXXLRZC2XHRAVPVNO36ESPOAF56XY"

totp = pyotp.TOTP(SECRET)

# Create window
root = tk.Tk()
root.title("EV Security")
root.geometry("400x300")
root.configure(bg="black")

# Title
title = tk.Label(root, text="EV Anti-Theft System",
                 font=("Arial", 16, "bold"),
                 fg="white", bg="black")
title.pack(pady=20)

# OTP Entry
entry = tk.Entry(root, font=("Arial", 24), justify="center")
entry.pack(pady=10)

# Status Label
status = tk.Label(root, text="Enter 6-digit OTP",
                  font=("Arial", 12),
                  fg="white", bg="black")
status.pack(pady=10)

# Verify function
def verify():
    code = entry.get()
    if totp.verify(code):
        status.config(text="Access Granted", fg="green")
    else:
        status.config(text="Invalid OTP", fg="red")

# Button
button = tk.Button(root, text="Unlock",
                   font=("Arial", 14),
                   command=verify)
button.pack(pady=20)

root.mainloop()

