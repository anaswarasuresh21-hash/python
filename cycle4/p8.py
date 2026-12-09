def compare(S1, S2, n):
    if S1[:n] == S2[:n]:
        return True
    else:
        return False

print("Comparison of characters")
print("")
S1 = input("Enter first string: ")
S2 = input("Enter second string: ")
n = int(input("Enter number of characters: "))

print(compare(S1, S2, n))
