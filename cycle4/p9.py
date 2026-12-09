def add(*args):
    """This function adds variable length integer arguments."""
    total = 0

    for i in args:
        total += i

    return total

print("Docstring example")
print("")
print("Sum =", add(10, 20, 30))
print("Sum =", add(5, 10, 15, 20))

print(add.__doc__)
