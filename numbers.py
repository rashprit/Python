try:
    n = int(input("enter a number: "))
    if n<0:
        print("Invalid")
    for i in range(n):
        n=n+i
    print(n)
except ValueError:
    print("Invalid input! Please enter a numeric value.")