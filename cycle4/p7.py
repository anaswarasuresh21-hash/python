def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact = fact * i
    return fact
print("Sum of the series")
print("")
n = int(input("Enter the number of terms: "))
total = 0
for i in range(1, n+1):
    total = total + (i**i) / factorial(i)
print("Sum of the series =", total)
