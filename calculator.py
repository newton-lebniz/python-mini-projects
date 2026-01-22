import sys

def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: division by zero"
    return x / y

def fact(x):
    if x < 0 :
        return "Error: Factorial only works for non-negative integers"

    x = int(x)
    result = 1
    for i in range(1, x + 1):
        result *= i
    return result

def per(marks_obtained, total_marks):
    if total_marks == 0:
        return "Error: total marks cannot be zero"
    return (marks_obtained / total_marks) * 100


def main():
    while True:
        print("\nCalculator")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Factorial")
        print("6. Percentage")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == "7":
            print("BYE")
            sys.exit()

        elif choice in ["1", "2", "3", "4", "6"]:
            t = float(input("Enter 1st number: "))
            n2 = float(input("Enter 2nd number: "))

            if choice == "1":
                print(add(t, n2))
            elif choice == "2":
                print(sub(t, n2))
            elif choice == "3":
                print(multiply(t, n2))
            elif choice == "4":
                print(divide(t, n2))
            elif choice == "6":
                print(per(t, n2))

        elif choice == "5":
            n = float(input("Enter number: "))
            print(fact(n))

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
