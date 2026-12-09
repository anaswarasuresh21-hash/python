import calendar

print("Leap Year or Not")
print("----------------")
year=int(input("Enter a year:"))
if calendar.isleap(year):
    print(f'{year} is a leap year')
else:
    print(f'{year} is not a leap year')
