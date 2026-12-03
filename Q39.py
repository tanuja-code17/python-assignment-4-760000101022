x = 10

def modify():
    global x
    x = x + 5
    print("Inside function modified x:", x)

print("Before function call x:", x)
modify()
print("After function call x:", x)
