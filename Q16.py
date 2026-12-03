def find_greatest(a, b, c):
    if a >= b and a >= c:
        print("Greatest:", a)
    elif b >= a and b >= c:
        print("Greatest:", b)
    else:
        print("Greatest:", c)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
find_greatest(a, b, c)
