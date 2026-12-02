import tkinter as tk

window = tk.Tk()
window.title("calc")
window.geometry("250x380")

entry = tk.Entry(window)
entry.grid(columnspan=4, ipadx=70)

keyboard = [
    ["%", "ce", "c", "back"],
    [1,     2,    3,  "x"],
    [4,     5,    6,  "/"],
    [4,     5,    6,  "+"],
    ["=",   0,   ".", "-"],
]

for y, row in enumerate(keyboard):
    for x, sym in enumerate(row):
        tk.Button(window, text=sym, width=5, height=2).grid(row=y, column=x, padx=2, pady=2)

window.mainloop()