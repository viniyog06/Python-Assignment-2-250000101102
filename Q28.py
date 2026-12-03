# 28. Write a program to check whether a character is a vowel or consonant.

ch = input("Enter an alphabet character: ")

if len(ch) == 1 and ch.isalpha():
    if ch.lower() in "aeiou":
        print(ch, "is a vowel.")
    else:
        print(ch, "is a consonant.")
else:
    print("Invalid input. Please enter a single alphabet character.")
