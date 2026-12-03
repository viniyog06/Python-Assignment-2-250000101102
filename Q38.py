# 38. Write a program to calculate the sum of digits of a given number.

num = int(input("Enter an integer: "))

n = abs(num)
digit_sum = 0
while n > 0:
    digit_sum += n % 10
    n //= 10

print("Sum of digits:", digit_sum)
