from datetime import date
from utils import add, subtract, multiply, divide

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

    print()
    print("Testing division by zero:")
    divide(10, 0)

if __name__ == "__main__":
    main()
