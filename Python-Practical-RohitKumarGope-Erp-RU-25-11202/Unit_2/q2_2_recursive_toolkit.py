# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 2
# Question: 2.2

operations = 0  # global counter


def count_op():
    global operations
    operations += 1


def fib(n):
    count_op()
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def factorial(n):
    count_op()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    count_op()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, lo=0, hi=None):
    count_op()
    if hi is None:
        hi = len(lst) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, hi)
    return binary_search(lst, target, lo, mid - 1)


def greet(name, greeting="Hello", punctuation="!"):
    count_op()
    local_note = "local variable"  # not visible outside
    return f"{greeting}, {name}{punctuation}"


def read_list():
    return [int(x) for x in input("Enter integers separated by spaces: ").split()]


def pipeline(data):
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    print("Original   :", data)
    print("No negatives:", cleaned)
    print("Evens       :", evens)
    print("10% discount:", discounted)
    print("Squared     :", squared)


def main():
    while True:
        print("\n1.Recursion  2.Args & Scope  3.Lambda Pipeline  4.Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            n = int(input("Enter n (>=0): "))
            print("Fibonacci:", [fib(i) for i in range(n + 1)])
            print(f"{n}! =", factorial(n))
            lst = sorted(read_list())
            print("Recursive sum:", list_sum(lst))
            t = int(input("Binary search target: "))
            print("Index:", binary_search(lst, t))
        elif ch == "2":
            print(greet("Rohit"))
            print(greet("Rohit", punctuation="?", greeting="Hi"))
            print("Total operations executed so far:", operations)
        elif ch == "3":
            pipeline(read_list())
        elif ch == "4":
            print("Goodbye! Total operations:", operations)
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
