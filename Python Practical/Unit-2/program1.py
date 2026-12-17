# Unit 2 - Question 2.2
# Functions, Recursion, Lambda, Map and Filter

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

def list_sum(data):
    if not data:
        return 0
    return data[0] + list_sum(data[1:])

def binary_search(data, target):
    if not data:
        return -1

    mid = len(data) // 2

    if data[mid] == target:
        return mid
    elif target < data[mid]:
        return binary_search(data[:mid], target)
    else:
        result = binary_search(data[mid+1:], target)
        return -1 if result == -1 else mid + 1 + result

def calculate(a, b=10):
    global operations
    operations += 1
    return a + b

while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Function Arguments")
    print("6. Data Pipeline")
    print("7. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:
        data = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(data))

    elif choice == 4:
        data = sorted(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Enter search value: "))
        print("Index:", binary_search(data, target))

    elif choice == 5:
        print("Default argument:", calculate(5))
        print("Keyword argument:", calculate(a=10, b=20))
        print("Operations:", operations)

    elif choice == 6:
        data = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, data))
        even = list(filter(lambda x: x % 2 == 0, clean))
        squared = list(map(lambda x: x ** 2, even))
        discounted = list(map(lambda x: x * 0.9, squared))

        print("Cleaned:", clean)
        print("Even:", even)
        print("Squared:", squared)
        print("Discounted:", discounted)

    elif choice == 7:
        break

    else:
        print("Invalid choice")
