import tkinter as tk

window = tk.Tk()
window.title("calc")
window.geometry("250x380") 

display = tk.Frame(window)
keyboard = tk.Frame(window)

display.pack(fill="x")
keyboard.pack(fill="both", expand=True)

entry = tk.Entry(display)

keyboardC = [
    ["%", "ce", "c", "back"],
    [1,     2,    3,  "*"],
    [4,     5,    6,  "/"],
    [4,     5,    6,  "+"],
    ["=",   0,   ".", "-"],
]

for y, row in enumerate(keyboardC):
    for x, sym in enumerate(row):
        tk.Button(keyboard, text=sym).grid(row=y, column=x, sticky="nsew", padx=1, pady=1)
        keyboard.columnconfigure(x, weight=1)
        keyboard.rowconfigure(y, weight=1)

window.mainloop()