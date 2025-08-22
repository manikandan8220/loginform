import tkinter as tk
from tkinter import messagebox


def validate_login():
    username = entry_username.get().strip()
    password = entry_password.get().strip()

    # Validation: fields should not be empty
    if not username or not password:
        lbl_message.config(text="⚠️ Both fields are required", fg="red")
        root.title("Login Failed")
    elif username == "admin" and password == "1234":
        lbl_message.config(text="✅ Login Successful", fg="green")
        root.title("Login Successful")
    else:
        lbl_message.config(text="❌ Invalid Credentials", fg="red")
        root.title("Invalid Login")


def clear_fields():
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    lbl_message.config(text="", fg="black")
    root.title("User Login Form")


# ----------------- UI Setup -----------------
root = tk.Tk()
root.title("User Login Form")
root.geometry("400x250")
root.resizable(False, False)

# Top Frame for grouping
frame = tk.Frame(root, padx=20, pady=20)
frame.grid(row=0, column=0)

# Username
tk.Label(frame, text="Username:").grid(row=0, column=0, sticky="w", pady=5)
entry_username = tk.Entry(frame, width=30)
entry_username.grid(row=0, column=1, pady=5)

# Password (masked)
tk.Label(frame, text="Password:").grid(row=1, column=0, sticky="w", pady=5)
entry_password = tk.Entry(frame, width=30, show="*")
entry_password.grid(row=1, column=1, pady=5)

# Message Label (dynamic)
lbl_message = tk.Label(frame, text="", font=("Arial", 10, "bold"))
lbl_message.grid(row=2, column=0, columnspan=2, pady=10)

# Buttons
btn_login = tk.Button(frame, text="Login", width=12, command=validate_login)
btn_login.grid(row=3, column=0, pady=10)

btn_clear = tk.Button(frame, text="Clear", width=12, command=clear_fields)
btn_clear.grid(row=3, column=1, pady=10)

root.mainloop()
