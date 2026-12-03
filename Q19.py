def check_palindrome(s):
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")

s = input("Enter a string: ")
check_palindrome(s)
