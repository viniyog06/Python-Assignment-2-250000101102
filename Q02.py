# 2. Write a program to demonstrate floor division and modulus operators.

a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))

if b != 0:
    print("Floor Division (a // b):", a // b)
    print("Modulus (a % b):", a % b)
else:
    print("Divisor cannot be zero.")
