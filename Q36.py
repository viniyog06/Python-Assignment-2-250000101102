# 36. Write a program to reverse a given integer using a while loop.

num = int(input("Enter an integer: "))

sign = -1 if num < 0 else 1
n = abs(num)
rev = 0

while n > 0:
    rev = rev * 10 + (n % 10)
    n //= 10

print("Reversed integer:", sign * rev)
