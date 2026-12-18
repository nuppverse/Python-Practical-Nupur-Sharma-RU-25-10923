# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, x, y=None):
    if choice == "1":
        return x + y
    if choice == "2":
        return x - y
    if choice == "3":
        return x * y
    if choice == "4":
        return x / y
    if choice == "5":
        return x ** y
    if choice == "6":
        if x < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(x)
    if choice == "7":
        return math.log(x)
    if choice == "8":
        return math.sin(math.radians(x))
    if choice == "9":
        return math.cos(math.radians(x))
    if choice == "10":
        return math.tan(math.radians(x))
    raise ValueError("Invalid operation.")

while True:
    print("\n1 Add 2 Subtract 3 Multiply 4 Divide 5 Power")
    print("6 Square root 7 Natural log 8 Sin 9 Cos 10 Tan 0 Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break
    try:
        x = float(input("Enter first value: "))
        y = None
        if choice in {"1", "2", "3", "4", "5"}:
            y = float(input("Enter second value: "))
        result = calculate(choice, x, y)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        record = f"Operation {choice}: result = {result}"
        history.append(record)
        print(record)
    finally:
        print("Audit: calculation attempt completed.")

print("\n--- VALID CALCULATION HISTORY ---")
for item in history:
    print(item)
