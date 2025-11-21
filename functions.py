def sum(a, b):
    return a+b

if __name__ == "__main__":
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Sum:", sum(a, b))
    except ValueError:
        print("Invalid input! Please enter numeric values.")

