def find_largest(lst):
    largest = lst[0]
    for x in lst:
        if x > largest:
            largest = x
    print("Largest element:", largest)

nums = [14, 67, 23, 89, 5, 42]
print("List:", nums)
find_largest(nums)
