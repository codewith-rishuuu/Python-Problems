# Write a program to read a number and check whether it is prime or not from math.integer import factorial


def check(n):
    if n <= 1:
        return "Not Prime"
    for i in range(2, n):
        if n % i == 0:
            return "Not Prime"

    return "Prime"

# Write a program to display all prime numbers from 1 to n
def display(n):
    for i in range (2, n):
        if n % i ==0:
            print(i, end=" ")

# Write a program to display the first n prime numbers.
def display(n):
    for i in range(2, n):
        if n % i==0:
            print(i, end=" ")

# Write a pgm to check whether a number is an Armstrong number or not.
def armstrong(n):
    digits = len(str(n))
    total = 0

    for i in str(n):
        total += int(i) ** digits

    if total == n:
        return "Armstrong Number"
    else:
        return "Not Armstrong Number"

# Write a program to check whether a number is a perfect number.
def check(n):
    total=0

    for i in range(1, n):
        if n%i==0:
            total+=i

            if total == n:
                return "Perfect Number"
            else:
                return "Not a Perfect Number"
             

# Write a program to check whether a number is a strong number (sum of factorials of its digits).       
def strong(n):
    total = 0
    for i in range(1, n):
        total += factorial(i)

        if total == n:
            return "Strong Number"
        else:
            return "Not a Strong Number"

# Write a program to check whether a number is an automorphic number.
def num(n):
    square = n*n
    if str(square).endswith(str(n)):
        return "Automorphic Number"
    else:
        return "Not an Automorphic Number"

# Write a program to check whether a number is a Harshad (Niven) number.
def num(n):
    total = 0

    for i in str(n):
        total+= int(i)
        if n % total == 0:
            return "Harshad Number"
        else:
            return "Not a Harshad Number"

# Write a program to find all factors (divisors) of a number n.
def factor(n):
    factors = []
    for i in range(1, n+1):
        if n%i==0:
            factors.append(i)
    return factors

# Write a program to count the number of factors of a number n.
def factorial(n):
    factors = []
    for i in range(1, n+1):
        total += i
        if n%i==0:
            factors.append(i)
    return factors


