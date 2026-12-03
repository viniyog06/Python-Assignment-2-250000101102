# 50. Write a program to print the following pattern using nested loops: ***** / **** / *** / ** / *.

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()
