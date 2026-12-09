# Python Lab Programs

Python programs for the Python lab record (Cycles 4–6). Each cycle has its own folder; programs are named `p1.py`, `p2.py`, … in the order of the lab questions.

## Running

```bash
cd cycle4
python3 p1.py
```

Notes:

- Cycle 5 uses a user-defined module (`palindrome.py`) and a package (`graphics/`). Run `p4.py` and `p5.py` from inside the `cycle5` folder so the imports are found.
- Cycle 6 programs read `sample.txt` and `data.csv`, which are included in the `cycle6` folder. Run them from inside that folder. Program 1 uses `match`/`case`, which needs Python 3.10 or newer.

## Cycle 4 – Functions, recursion and lambda

| Program | Aim |
|---|---|
| p1.py | Write a Python program to print the Fibonacci series using recursion. |
| p2.py | Write a Python program to implement a menu-driven calculator. Use separate functions for the different operations. |
| p3.py | Write a Python program to print the nth prime number. Use a function to check whether a number is prime or not. |
| p4.py | Write lambda functions to find the area of a square, rectangle and triangle. |
| p5.py | Write a Python program to display the powers of 2 using an anonymous function. |
| p6.py | Write a Python program to display the multiples of 3 using an anonymous function. |
| p7.py | Write a Python program to sum the series 1/1! + 4/2! + 27/3! + ….. + nth term. |
| p8.py | Write a function called compare which takes two strings S1 and S2 and an integer n as arguments. The function should return True if the first n characters of both the strings are the same, else it should return False. |
| p9.py | Write a Python program to add variable length integer arguments passed to a function. Also demonstrate the use of docstrings. |
| p10.py | Write a Python program using functions to implement the formulae for permutations and combinations. The number of permutations of n objects taken r at a time is p(n, r) = n!/(n − r)!. The number of combinations of n objects taken r at a time is c(n, r) = n!/(r! * (n − r)!). |

## Cycle 5 – Modules and packages

| Program | Aim |
|---|---|
| p1.py | Write a Python program to check whether a given year is a leap year or not using the calendar module. |
| p2.py | Write a Python program to display the current date and time, year, month, week number, weekday, day of the year, day of the month and day of the week using the time and datetime modules. |
| p3.py | Write a Python program to display yesterday’s, today’s and tomorrow’s dates using the datetime module. |
| p4.py | Write a Python program to find the longest palindromic substring of a given string using a user-defined module that checks whether a string is a palindrome. |
| p5.py | Write a Python program to create a package graphics with the modules rectangle and circle and a sub-package graphics3d with the modules cuboid and sphere, and use them to find the area and perimeter of each shape. |

## Cycle 6 – Classes, inheritance, files and CSV

| Program | Aim |
|---|---|
| p1.py | Define a class to represent a bank account. Include the following details: name of the depositor, account number, type of account and balance amount in the account. Write methods to assign initial values, to deposit an amount, to withdraw an amount after checking the balance, and to display details such as name, account number, account type and balance. |
| p2.py | Create a class Publisher with attributes publisher id and publisher name. Derive class Book from Publisher with attributes title and author. Derive class Python from Book with attributes price and no_of_pages. Write a program that displays information about a Python book. Use base class constructor invocation and method overriding. |
| p3.py | Write a Python program to read a file line by line and store it into a list. |
| p4.py | Write a Python program to copy the odd lines of one file to another file. |
| p5.py | Write a Python program to read each row from a given csv file and print a list of strings. |
| p6.py | Write a Python program to read specific columns of a given CSV file and print the content of the columns. |
| p7.py | Write a Python program to write a Python dictionary to a csv file. After writing the CSV file, read the CSV file and display the content. |
