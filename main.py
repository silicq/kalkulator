# Import function exit() to stop the program. I have got a hint from Gemini.
# I asked "Is it possible to prevent the execution of the following code in Python if the check at the beginning turns out to be false?"
from sys import exit

# variable "str" for stop the program at any moment
stop_symbol = "#"

# Greetings and little instruction 
print("Hello! That is an easy calculator for kids. Enjoy!\nTo stop the program, type", f'"{stop_symbol}"\n')

# Function what is returns True if symbol equal # or any other stop_symbol
def isit_end(symbol):
    if symbol == stop_symbol:
        print("Thank you for coming!")
        input("Press Enter to exit program.")
        # sys.exit() because of AI hint. Same hint as an import sys
        exit()
    return False

# A list of symbols, what user allowed to write
allowed_symbols = [ "+", "-", "*", "/", "**", "%", "#"]

first = input("Write your first number: ")
isit_end(first)

# Empty lists for loops. The exception is numbers. We are asking, cause we don`t need to start our loop with asking digits
numbers = [float(first)]
symbols = []
symbol = ""

while True:
    while symbol not in allowed_symbols:
        symbol = input("Write a symbol: ")
        if symbol not in allowed_symbols: print("It is not allowed symbol.")
    isit_end(symbol)
    symbols.append(symbol)
    
    last_num = float(input("Write your additional number: "))
    isit_end(last_num)
    numbers.append(last_num)
    
    if input("Type y/n if you are done: ") == "y":
        sentence = ""
        for i, n in enumerate(numbers):
            sentence += f" {n} {symbols[i] if i<len(symbols) else ''}"
        print(sentence, "=", eval(sentence))
    print("\n")
    symbol = ""