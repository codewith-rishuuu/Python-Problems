# Conditions(If, Else, Elif)

# Write a program with using functions to read a number and check whether it is even or odd.
def even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
    print("Even or Odd:",even_odd(10))

# Write a program to read a number and check whether it is positive, negative or zero.
def num(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"
    print("Positive.Negative or Zero:", num(10))

# Write a program to read three numbers and find the largest among them
def num(a, b, c):
    if a>b and a>c:
        return "a is greater"
    elif b>a and b>c:
        return" b is greater"
    else:
        return "c is greater"
    print("Greater Number;", num(30, 20, 10))

# Write a program to read three numbers and find the smallest among them.
    def num(a, b, c):
        if a<b and a<c:
            return "a is smallest"
        elif b<a and b<c:
            return "b is smallest"
        else:
            return "c is smallest"
        print("Smallest Number:", num(30, 20, 10))

# Write a program to read a year and check whether it is a leap year or not.
def leap_year(y):
    if (y // 4 == 0 and y // 100 != 0) or (y // 400 == 0):
        return "Leap Year"
    else:
        return "Not a Leap Year"
    print("Leap Year:", leap_year(2020))

# Write a program to read a character and check whether it is a vowel or a consonant.
def vs(c):
    if c in ('a', 'e', 'i', 'o', 'u'):
        return "Vowel"
    else:
        return "Consonant"
    print ("Vowel or Consonant:", vs('z'))

# Write a program to read a character and check whether it is an alphabet, digit or special symbol.
def char(c):
    if c.isalpha():
        return "Alphabet"
    elif c.isdigit():
        return "Digit"
    else:
        return "Special Symbol"
    print("Alphabet, Digit or Special Symbol:", char('z'))

# Write a program to read the marks of a student and print the grade (A/B/C/D/Fail).
def marks(m):
    if m>=90:
        return "A"
    if m<= 90 and m>=80:
        return "B"
    if m<= 80 and m>=70:
        return "C"
    if m<= 70 and m>=60:
        return "D"  
    else:
        return "Fail"
    print("Grade:", marks(85))

# Write a program to read a number and check whether it is divisible by both 3 and 5.
def num(a):
    if (a%3==0) and (a%5==0):
        return "Divisible by 3 and 5"
    print("Divisible by 3 and 5:", num(15))

# Write a program to read the age of a person and check whether they are eligible to vote.
def vote(a):
    if a>=18:
        return "Eligible to vote"
    else:
        return "Not eligible"
    print("Eligible to vote or Not:", vote(20))

