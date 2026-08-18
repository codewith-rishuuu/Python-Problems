# Working with the digits of a number

# Write a program to count the number of digits in a number n.
def count_digits(n):
    count=0
    for i in str(n):
        count+=1
        print(i, end=" ")
        print("total digits in", n, "is:", count)
count_digits(100098736363737)

# Write a program to display all the digits of a number n (one per line).
def display_digits(n):
    for i in str(n):
        print(i)
display_digits(1234567890)

# Write a program to find the sum of all digits of a number n
def sum1(n):
    sum=0
    for i in str(n):
        sum+=int(i)
    print("Sum of digits in", n, "is:", sum)
sum1(1234567890123456789)

# Write a program to find the product of all digits of a number n.
def pro(n):
    product=1
    for i in str(n):
        product*=int(i)
    print("Product of digits in", n, "is:", product)

# Write a program to reverse a number n.
def reverse(n):
    for i in str(n)[::-1]:
        print(i, end=" ")

# Write a program to find the largest digit in a number n.
def largest_digit(n):
    largest=0
    for i in str(n):
        if int(i)>largest:
            largest=int(i)
    print("Largest digit in", n, "is:", largest)

# Write a program to find the smallest digit in a number n.
def smallest_digit(n):
    smallest=0
    for i in str(n):
        if int(i)<smallest:
            smallest=int(i)
    print("Smallest digit in", n, "is:", smallest)

# Write a program to count the number of even digits and odd digits in a number n.
def count(n):
    even=0
    odd=0
    for i in str(n):
        if int(i)%2==0:
             even+=1
        else:
            odd+=1
    print("Number of even digits in", n, "is:", even)
    print("Number of odd digits in", n, "is:", odd)

# Write a program to check whether a number n is a palindrome
def num(n):
    if str(n)==str(n)[::-1]:
        print(n, "is a palindrome")
    else:
        print(n, "is not a palindrome")

# Write a program to replace all zeros in a number n.
def rep(n):
    replace=0
    for i in str(n):
        if int(i)==0:
            replace+=1
            return replace
        print("Number of 0's in", n, "is:", replace)

# Write a program to replace all zeros in a number n with the digit 5.
def rep(n):
    replace=0
    for i in str(n):
        if int(i)==0:
            replace== "5"
        else:
            replace+= i
            print("Number of 0's in", n, "is:", replace)


# Write a program to find the sum of the first and last digit of a number n
def sum(n):
    first=int(str(n)[0])
    last=int(str(n)[-1])

    return first + last
print(sum(100001))

