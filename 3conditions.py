# a = 5
# b = 5

# if (a == b):
#   print("a is same as b")
# else:
#   print("a is not same as b")




# a = float(input("First number: "))
# b = float(input("Second number: "))

# print(f"Sum: {a + b}")
# print(f"Difference: {a - b}")
# print(f"Product: {a * b}")

# if b != 0:
#     print(f"Quotient: {a / b}")
# else:
#     print("Cannot divide by zero")


grade = int(input("Enter grade: "))

if 90 <= grade <= 100:
    print("A")
elif 80 <= grade < 90:
    print("B")
elif 70 <= grade < 80:
    print("C")
elif 60 <= grade < 70:
    print("D")
else:
    print("F")