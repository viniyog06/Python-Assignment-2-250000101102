# 17. Write a program to check whether a number is even or odd using a bitwise operator.

num = int(input("Enter an integer: "))

if num & 1 == 0:
    print(num, "is Even.")
else:
    print(num, "is Odd.")
