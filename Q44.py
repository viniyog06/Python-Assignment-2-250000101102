# 44. Write a program to print all pairs of numbers from 1 to 5 using nested loops.

for i in range(1, 6):
    for j in range(1, 6):
        print(f"({i}, {j})", end=" ")
    print()
