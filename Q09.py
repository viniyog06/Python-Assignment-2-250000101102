# 9. Write a program to calculate the last digit of a given integer using arithmetic operators.

num = int(input("Enter an integer: "))

last_digit = abs(num) % 10
print("Last digit:", last_digit)
