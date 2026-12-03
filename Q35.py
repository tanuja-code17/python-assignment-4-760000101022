def sum_and_product(a, b):
    s = a + b
    p = a * b
    return s, p

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
s, p = sum_and_product(x, y)
print("Sum:", s)
print("Product:", p)
