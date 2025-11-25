x = int(input("enter the desired number "))
y = int(input("enter the desired number "))
op = input("enter the operation ")


def add(a, b):
    return a+b


def subtract(a, b):
    return a-b


def multiply(a, b):
    return a*b


def division(a, b):
    if b == 0:
        return "Error: cannot divide by zero"
    else:
        return a/b


if op == "+":
    print(add(x, y))
elif op == "-":
    print(subtract(x, y))
elif op == "*":
    print(multiply(x, y))
else:
    print(division(x, y))
