import tkinter as tk
from tkinter import ttk

def encrypt_a1z26(text):
    result = []
    for char in text.upper():
        if char.isalpha():
            result.append(str(ord(char) - ord('A') + 1))
        elif char == " ":
            result.append("/")
    return " ".join(result)

def decrypt_a1z26(text):
    result = []
    words = text.split("/")
    for word in words:
        letters = word.strip().split()
        for number in letters:
            if number.isdigit():
                num = int(number)
                if 1 <= num <= 26:
                    result.append(chr(num + ord('A') - 1))
        result.append(" ")
    return "".join(result).strip()

def encrypt_text():
    input_text = input_box.get("1.0", tk.END).strip()
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, encrypt_a1z26(input_text))

def decrypt_text():
    input_text = input_box.get("1.0", tk.END).strip()
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, decrypt_a1z26(input_text))

# Main window
root = tk.Tk()
root.title("A1Z26 Encryption Tool")
root.geometry("520x440")
root.configure(bg="#1d1d1d")
root.resizable(False, False)

# Style
style = ttk.Style()
style.theme_use("clam")

style.configure("TLabel",
                background="#1d1d1d",
                foreground="#d9d9d9",
                font=("Arial", 11))

style.configure("TButton",
                background="#2a2a2a",
                foreground="#d9d9d9",
                font=("Arial", 10),
                borderwidth=0)

style.map("TButton",
          background=[("active", "#3a3a3a")],
          foreground=[("active", "#ffffff")])

# IMPORTANT: Style the frame to remove white box
style.configure("Dark.TFrame", background="#1d1d1d")

# Title
title_label = ttk.Label(root,
                        text="A1Z26 Cipher Encrypt / Decrypt Tool",
                        font=("Arial", 14, "bold"))
title_label.pack(pady=10)

# Input
input_label = ttk.Label(root, text="Input Text:")
input_label.pack()

input_box = tk.Text(root,
                    height=6,
                    width=58,
                    bg="#2a2a2a",
                    fg="#d9d9d9",
                    insertbackground="#d9d9d9",
                    relief="flat")
input_box.pack(pady=8)

# Buttons (fixed frame)
button_frame = ttk.Frame(root, style="Dark.TFrame")
button_frame.pack(pady=10)

encrypt_button = ttk.Button(button_frame,
                            text="Encrypt",
                            command=encrypt_text)
encrypt_button.grid(row=0, column=0, padx=10)

decrypt_button = ttk.Button(button_frame,
                            text="Decrypt",
                            command=decrypt_text)
decrypt_button.grid(row=0, column=1, padx=10)

# Output
output_label = ttk.Label(root, text="Output Text:")
output_label.pack()

output_box = tk.Text(root,
                     height=6,
                     width=58,
                     bg="#2a2a2a",
                     fg="#d9d9d9",
                     insertbackground="#d9d9d9",
                     relief="flat")
output_box.pack(pady=8)

root.mainloop()