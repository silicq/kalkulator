print("Hello! That is an easy calculator for kids.\nEnjoy!")

symbols = [ "+", "-", "*", "/", "**"]

first = float(input("First number: "))
second = float(input("Second number: "))
symbol = input(f"Write one of the symbols: {", ".join(symbols)}\n")

if symbol in symbols:
    print(f"Here is your answer\n{first} {symbol} {second} = {eval(f"{first} {symbol} {second}")}")