def string_length(s):
    count = 0
    for ch in s:
        count = count + 1
    print("Length of string:", count)

s = input("Enter a string: ")
string_length(s)
