# 10. Write a program to calculate the sum of the digits of a two-digit number.

num = int(input("Enter a two-digit number: "))

n = abs(num)
tens = n // 10
ones = n % 10
print("Sum of digits:", tens + ones)
