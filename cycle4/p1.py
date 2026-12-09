def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
print("")
print("Fibonacci series")
print("")
n=int(input("enter the number:"))
for i in range(n):
    print(fib(i),end=" ")
print()
