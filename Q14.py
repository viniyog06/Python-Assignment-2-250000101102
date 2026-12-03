# 14. Write a program to check whether a number is divisible by both 3 and 5 using logical operators.

num = int(input("Enter an integer: "))

if num % 3 == 0 and num % 5 == 0:
    print(num, "is divisible by both 3 and 5.")
else:
    print(num, "is not divisible by both 3 and 5.")
