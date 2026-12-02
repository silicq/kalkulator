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
        try:
            symbol = float(symbol)
            return symbol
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
def solve(n1, op, n2):
    if op == "+":
        return n1+n2
    if op == "-":
        return n1-n2
    if op == "*":
        return n1*n2
    if op == "/":
        return n1/n2
    if op == "**":
        return n1**n2
    if op == "%":
        return n1%n2
    
# main function
def main():
    
    # Greetings and little instruction 
    print("Hello! That is an easy calculator for kids. Enjoy!\nTo stop the program, type", f'"{STOP}"\n')
    
    # Try function, will go infinite until we get any Errors. We are trying to catch our custom Stop.
    try:
        # Get new number as first
        result = get_number()
        
        # String format for first result and for future actions
        sentence = str(result)
    
        # Infinite cycle until we got custom error Stop
        while True:
            # Get safe operation
            op = get_operation()
            # Get next number
            n = get_number()
            
            # Last result + New operation and + New number
            sentence = f"{sentence} {op} {str(n)} "
            before = result
            
            # Solution for new sentence
            result = solve(result, op, n)
            
            # Print result (f.ex. 10.0 - 5.0 = 5.0)
            print(f"{before} {op} {n} = {result}")
            
    except Stop:
        print("\nThank you for coming!")
        input("Press Enter to exit program.")

# Start of program. If file not named main.py or was imported in another code as module, that code will be not working
if __name__ == "__main__":
    main()