# 45. Write a program to demonstrate the use of the break statement in a loop.

for i in range(1, 11):
    if i == 6:
        print("Breaking loop at i =", i)
        break
    print(i)
