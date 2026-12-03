# 13. Write a program to check whether a number lies between 10 and 100 using logical operators.

num = float(input("Enter a number: "))

if num >= 10 and num <= 100:
    print(num, "lies between 10 and 100.")
else:
    print(num, "does not lie between 10 and 100.")
