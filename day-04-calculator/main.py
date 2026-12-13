def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: can't divide by zero"
    return a / b

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

print("Calculator (type 'q' as the operator to quit)")

result = get_number("First number: ")

while True:
    operator = input("Operator (+ - * /) or q to quit: ").strip()

    if operator == "q":
        print("Goodbye!")
        break

    if operator not in operations:
        print("That's not a valid operator.")
        continue

    next_number = get_number("Next number: ")
    result = operations[operator](result, next_number)
    print(f"Result: {result}")

    if isinstance(result, str):
        break