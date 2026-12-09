print("PROGRAM USING LAMBDA")
print("")
square = lambda s: s * s
rectangle = lambda l, b: l * b
triangle = lambda b, h: 0.5 * b * h
s = float(input("Enter side of square: "))
l = float(input("Enter length of rectangle: "))
b = float(input("Enter breadth of rectangle: "))
base = float(input("Enter base of triangle: "))
h = float(input("Enter height of triangle: "))
print("")
print("Area of Square =", square(s))
print("")
print("Area of Rectangle =", rectangle(l, b))
print("")
print("Area of Triangle =", triangle(base, h))
