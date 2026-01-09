import tkinter as tk
from tkinter import messagebox
import random 
import string

#-----------------------------WINDOW------------------#
root = tk.Tk()
use_numbers = tk.BooleanVar()
use_symbols = tk.BooleanVar()
root.title("Password Generator")
root.geometry("400x300")

#-----------------------------FUNCTIONS------------------#

def generate_password():
    length = int(length_entry.get())
    characters = string.ascii_letters # Always include letters
    if use_numbers.get():
        characters += string.digits
    
    if use_symbols.get():
        characters += string.punctuation
    
    if not characters:
        messagebox.showerror("Error", "Select at least one option")
        return
    
    password="".join(random.choice(characters) for _ in range(length))
    
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    
    
def copy_password():
    password = password_entry.get()
    if password == "":
        messagebox.showwarning("Warning", "No password to copy")
        
    else:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard")
        
    #-----------------------------UI------------------#
root.configure(bg="#f4f6f7")
title = tk.Label(
    root,
    text = "Password Generator",
    font=("Arial", 18, "bold"),
    bg="#f4f6f7",
    fg="#2c3e50")
title.pack()

length_label = tk.Label(
    root,
    text="Pasword Length:",
    font=("Arial", 11),
    bg="#f4f6f7"
)
length_label.pack()

length_entry = tk.Entry(root, width=10, font=("Arial", 11))
length_entry.pack(pady=5)

generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 11, "bold"),
    bg="#27ae60",
    fg="white",
    width=20,
    command=generate_password
)
generate_btn.pack(pady=10)
password_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 11)
)
password_entry.pack(pady=5)

numbers_check = tk.Checkbutton(
    root,
    text="Include Numbers (0-9)",
    variable=use_numbers
)
numbers_check.pack()

symbols_check = tk.Checkbutton(
    root,
    text="Include Symbols (!,@,#,$%)",
    variable=use_symbols
)
symbols_check.pack()

copy_btn = tk.Button(
    root,
    text="Copy to Clipboard",
    font=("Arial", 10, "bold"),
    width=20,
    command=copy_password
)
copy_btn.pack(pady=10)

root.mainloop()