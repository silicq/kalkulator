import tkinter as tk

# create an window
window = tk.Tk()
window.title("calc")
window.geometry("250x380") 
window.minsize(150, 200)

# display for numbers and keyboard. they have separate space inside the windows
display = tk.Frame(window)
keyboard = tk.Frame(window)

# two ways, how to fill a screen
display.pack(fill="x")
keyboard.pack(fill="both", expand=True) #fill whole screen

expr_var = tk.StringVar(value="")      # upper string for operations
current_var = tk.StringVar(value="0")  # lower string for new number

# font for display text in the label for numbers and font and canvas for keyboard
tk.Label(display, textvariable=expr_var, font=("Segoe UI", 12),
         anchor="e").pack(fill="x", padx=10)
tk.Label(display, textvariable=current_var, font=("Segoe UI", 36),
         anchor="e").pack(fill="x", padx=10)

# keyboard symbols
keyboardC = [
    ["%", "ce", "c", "back"],
    [1,     2,    3,  "*"],
    [4,     5,    6,  "/"],
    [4,     5,    6,  "+"],
    ["=",   0,   ".", "-"],
]

# placing all keys in their places
for y, row in enumerate(keyboardC):
    for x, sym in enumerate(row):
        tk.Button(keyboard, text=sym).grid(row=y, column=x, sticky="nsew", padx=1, pady=1)
        keyboard.columnconfigure(x, weight=1)
        keyboard.rowconfigure(y, weight=1)

# start of the window for the program
window.mainloop()