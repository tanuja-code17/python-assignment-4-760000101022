def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"
    for ch in s:
        if ch in vowels:
            count = count + 1
    print("Number of vowels:", count)

s = input("Enter a string: ")
count_vowels(s)
