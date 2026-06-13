from datetime import date
from utils import add, subtract, multiply, divide

def show_menu():
    print("\n--- Calculator Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

def get_numbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a, b

def main():
    print("Name: Md Nibir Ahmed")
    print("Date:", date.today())
    print()

    x = 15
    y = 7
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")

    result = divide(x, y)
    if result is not None:
        print(f"{x} / {y} = {result:.2f}")

    # interactive calculator
    while True:
        show_menu()
        choice = input("Pick an option (1-5): ")

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice, try again.")
            continue

        a, b = get_numbers()

        if choice == "1":
            print(f"Result: {add(a, b)}")
        elif choice == "2":
            print(f"Result: {subtract(a, b)}")
        elif choice == "3":
            print(f"Result: {multiply(a, b)}")
        elif choice == "4":
            result = divide(a, b)
            if result is not None:
                print(f"Result: {result:.2f}")

if __name__ == "__main__":
    main()
