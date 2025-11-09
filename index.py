import tkinter as tk
import random
import string

def generate():
    chars = string.ascii_letters + string.digits
    password = ''.join(random.choice(chars) for _ in range(8))
    result.set(password)

root = tk.Tk()
root.title("Password Generator")

result = tk.StringVar()

tk.Button(root, text="Generate", command=generate).pack(pady=10)
tk.Entry(root, textvariable=result, width=20).pack(pady=10)

root.mainloop()
