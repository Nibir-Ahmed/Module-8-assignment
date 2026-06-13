from datetime import date
from utils import add, subtract, multiply

def main():
    print("Name: Md Nibir Ahmed")
    print("Date:", date.today())
    print()

    x = 15
    y = 7
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")

if __name__ == "__main__":
    main()
