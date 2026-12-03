# 30. Write a program to calculate electricity charges using different slabs with nested if statements.

units = float(input("Enter electricity units consumed: "))

if units >= 0:
    if units <= 100:
        bill = units * 3.0
    else:
        if units <= 200:
            bill = (100 * 3.0) + (units - 100) * 5.0
        else:
            bill = (100 * 3.0) + (100 * 5.0) + (units - 200) * 7.5
    print("Total electricity bill: Rs.", bill)
else:
    print("Units cannot be negative.")
