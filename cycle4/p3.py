def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True

print("Nth Prime Number")
print("")
n = int(input("Enter n: "))
count = 0
num = 1

while count < n:
    num += 1
    if is_prime(num):
        count += 1

print("Nth prime number =", num)
