# Write a program to display all the natural numbers from 1 to n. (n is user inpu
def natural(n):
    for i in range(1, n+1):
        print(i, end=" ")

# Write a program to display all natural numbers from 1 to n in reverse order.
def reverse_natural(n):
    for i in range(n, 0, -1):
        print(i, end=" ")

# Write a program to display all even numbers from 1 to n.
def even(n):
    for i in range (1, n+1):
        if i%2 ==0:
            print(i, end=" ")

# Write a program to display all odd numbers from 1 to n.
def odd(n):
    for i in range(1, n+1):
        if i%2 !=0:
            print(i, end=" ")

# Write a program to display the sum of all even numbers from 1 to n.
def even(n):
    sum=0
    for i in range(1, n+1):
        if i%2 == 0:
            sum+=i
    print("Sum of even numbers from 1 to", n, "is:", sum)

# Write a program to display the sum of all odd numbers from 1 to n.
def odd(n):
    sum=0
    for i in range(1, n+1):
        if i%2 !=0:
            sum+=i
    print("Sum of odd numbers from 1 to", n, "is:", sum)

# Write a program to find the product of all natural numbers from 1 to n (factorial of n)
def pro(n):
    product=1
    for i in range(1, n+1):
        product*=i
    print("Product of all natural numbers from 1 to", n, "is:", product)

# Write a program to display the multiplication table of a number n.
def multiplication_table(n):
    table=1
    for i in range(1, 11):
        table=n*i
        print(n, "x", i, "=", table)

# Write a program to display all multiples of a number m up to n terms.
def multiples(m, n):
    for i in range(1, n+1):
        print(m * i, end=" ")

# Write a program to count how many numbers from 1 to n are divisible by 3.
def count(n):
    sum=0
    for i in range(1, n+1):
       if i%3 ==0:
              sum+=1
              print(i, end=" ") 
    print("Count of numbers divisible by 3:", sum)

# Write a program to display all numbers from 1 to n that are divisible by 3 or 5
def count(n):
    sum=0
    for i in range(1, n+1):
        if i%3 == 0 or i%5 == 0:
            sum+=1
        print(i, end=" ")
    print("Count of numbers divisible by 3 or 5:", sum)