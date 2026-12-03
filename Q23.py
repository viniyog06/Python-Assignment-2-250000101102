# 23. Write a program to find the greatest among two numbers.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("Greatest number:", a)
elif b > a:
    print("Greatest number:", b)
else:
    print("Both numbers are equal.")
