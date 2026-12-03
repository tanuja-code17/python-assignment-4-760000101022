def check_prime(n):
    if n <= 1:
        print("Not prime")
        return
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime number")
    else:
        print("Not prime")

n = int(input("Enter a number: "))
check_prime(n)
