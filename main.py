from history import Database

db = Database("./history")

# Available operations and STOP symbol
operations = [ "+", "-", "*", "/", "**", "%", "#"]
STOP = "#"

# Hint from A.I. how to make a custom "raise Stop" for try: expect:
class Stop(Exception):
    pass

def ask(prompt):
    text = input(prompt)
    if text == STOP:
        raise Stop
    return text

# Function what gets a float number if it is or raise Stop to stop the program 
def get_number():
    while True:
        symbol = ask("Write your number: ")
        
        # Fix percents
        percent = False
        if symbol.endswith("%"):
            percent = True
            
            # Delete % before it goes into str() function
            symbol = symbol[0:-1]
        try:
            symbol = float(symbol)
            return symbol, percent
        except:
            print("It is not allowed format!")
        

# Function what gets a operation if it is or raise Stop to stop the program 
def get_operation():
    while True:
        symbol = ask("Write your operation: ")
        if symbol in operations:
            return symbol
        
        print("It is not allowed operation!")

# function to check operations. TODO make it simpler with operations module (hint from A.I.)
def solve(n1, op, n2, p):
    if op == "+":
        return n1+(n2/100*n1) if p else n1+n2
    if op == "-":
        return n1-(n2/100*n1) if p else n1-n2
    if op == "*":
        return n1*(n2/100) if p else n1*n2
    if op == "/":
        return n1/(n2/100) if p else n1/n2
    if op == "**":
        return n1**n2
    if op == "%":
        return n1%(n2/100*n1) if p else n1%n2
    
# main function
def main():
    
    # Greetings and little instruction 
    print("Hello! That is an easy calculator for kids. Enjoy!\nTo stop the program, type", f'"{STOP}"\n')
    
    # Try function, will go infinite until we get any Errors. We are trying to catch our custom Stop.
    try:
        # Get new number as first
        result, percent = get_number()
        if percent:
            result /= 100
            print(f"Your first number is percent! It will be converted to decimal number: {result}")
        # String format for first result and for future actions
        sentence = str(result)
    
        # Infinite cycle until we got custom error Stop
        while True:
            # Get safe operation
            op = get_operation()
            # Get next number
            n, p = get_number()
            
            # Last result + New operation and + New number
            sentence = f"{sentence} {op} {str(n)}{"%" if p else ""}"
            before = result
            
            # Solution for new sentence
            result = solve(result, op, n, p)
            
            # Print result (f.ex. 10.0 - 5.0 = 5.0)
            print(f"{before} {op} {n}{"%" if p else ""} = {result}")
            
    except Stop:
        print("\nThank you for coming!")
        input("Press Enter to exit program.")

# Start of program. If file not named main.py or was imported in another code as module, that code will be not working
if __name__ == "__main__":
    main()


# Oppgave 2. 15% av 200 er 30
"""
Hello! That is an easy calculator for kids. Enjoy!
To stop the program, type "#"

Write your number: 200
Write your operation: *
Write your number: 15%
200.0 * 15.0% = 30.0
"""