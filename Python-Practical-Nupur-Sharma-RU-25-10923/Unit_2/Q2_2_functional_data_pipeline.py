# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 2
# Question Number: 2.2

operations = 0

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operations
    operations += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operations
    operations += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    global operations
    operations += 1
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(message="Welcome", punctuation="!"):
    global operations
    operations += 1
    print(message + punctuation)

def show_scope():
    local_value = "I am local"
    print(local_value, "| Global operation count:", operations)

def pipeline(numbers):
    global operations
    operations += 1
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.9, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return non_negative, evens, discounted, squared

while True:
    print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
    print("4 Recursive binary search  5 Data pipeline  6 Scope/demo  0 Exit")
    choice = input("Choose: ")
    try:
        if choice == "1":
            n = int(input("n (0-20): "))
            if not 0 <= n <= 20:
                raise ValueError("Enter a value from 0 to 20.")
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Non-negative integer (0-100): "))
            if not 0 <= n <= 100:
                raise ValueError("Enter a value from 0 to 100.")
            print("Factorial:", factorial(n))
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", values)
            print("Index:", binary_search(values, target))
        elif choice == "5":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            print("Non-negative:", pipeline(values)[0])
            print("Even values:", pipeline(values)[1])
            print("10% discounted evens:", pipeline(values)[2])
            print("Squared evens:", pipeline(values)[3])
        elif choice == "6":
            greet()
            greet(punctuation=".")
            show_scope()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
        print("Total operations executed:", operations)
    except ValueError as error:
        print("Input error:", error)
