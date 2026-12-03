def total_marks(m1, m2, m3):
    return m1 + m2 + m3

def percentage(total, max_marks=300):
    return (total / max_marks) * 100

name = "TANUJA"
m1 = 85
m2 = 90
m3 = 88

total = total_marks(m1, m2, m3)
percent = percentage(total)

print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percent)
