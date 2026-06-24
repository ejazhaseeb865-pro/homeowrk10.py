# Program to find the sum of numbers from 1 to n using while loop

n = int(input("Enter a number: "))

sum = 0
i = 1

while i <= n:
    sum = sum + i
    i = i + 1

print("Sum =", sum) 