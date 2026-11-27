



def computer(operator, x, y):
    if operator == 'add':
        print("Total:", x + y)
    elif operator == 'minus':
        print("Total:", x - y)
    elif operator == 'times':
        print("Total:", x * y)
    elif operator == 'divide':
        print("Total:", x / y)
    else:
        print("Invalid input")

print(26 * "=")
print("CALCULATOR".center(26))
print(26 * "=")

operators = input("add/minus/times/divide: ").strip().lower()
num1 = float(input("First number: ")).strip()
num2 = float(input("Second number: ")).strip()

computer(operators, num1, num2)