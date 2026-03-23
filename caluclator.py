# calculator program



a = float(input("give a value:" ))
b = float(input("give b value: "))
c = input("choose an operator: ")


if c == "+":
    print(f"adition: {a+b}")
elif c == "-":
    print(f"subtraction: {a-b}")
elif c == "*":
    print(f"multiplication: {a*b}")
elif c == "/":
    print(f"division; {a/b}")
else:
    print("not valid! please give valid values")