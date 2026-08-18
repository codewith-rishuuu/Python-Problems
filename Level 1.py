import utils.transport
import utils.session
# Warm up Exercises(Output, Variables, basic input)

#Write a program to print "Hello, World!" on the screen.
print("Hello, World")

# Write a program to read two numbers and print their sum using function.
def add(a,b):
    return a+ b
print("Sum :", add(10, 40))

# Write a program to read two numbers and print their sum, difference, product and quotient.
def aop(a, b):
    return a+ b
    return a- b
    return a* b
    return a/ b
print("sum :", aop(10, 20))
print("difference :", aop(10, 20))
print("product :", aop(10, 20))
print("quotient :", aop(10, 20))

# Write a program to read the radius of a circle and print its area and circumference.
def radius(r):
    return 3.14 * r * r
    return 2 * 3.14 * r
print("Area of circle :", radius(5))
print("Circumference of circle :", radius(5))

# Write a program to read the length and breadth of a rectangle and print its area and perimeter.
def side(l, b):
    return l * b
    return 2 * (l + b)
print("Area:", side(10, 20))
print("Perimeter:", side(10, 20))

# Write a program to swap two numbers using a third variable.
def swap(a, b):
    c = a
    a = b
    b = c
    return a, b
print("Swapped value:", swap(20, 30))

# Write a program to swap two numbers without using a third variable
def swap(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b
print("Swapped value:", swap(20, 30))

# Write a program to read a temperature in Celsius and convert it to Fahrenheit.
def celsius(c):
    return(c * 9/5) + 32
print("Temrature:", celsius(37))

# Write a program to read the marks of 5 subjects and print the total and average.
def marks(a1,a2,a3,a4,a5):
    total = a1 + a2 + a3 + a4 + a5
    average = total/5
    return total, average
print("Total and Average:", marks(80, 90, 70, 60, 50))

# Write a program to read seconds and convert them into hours, minutes and seconds
def seconds(s):
    hours = s // 3600
    minutes = (s % 3600) // 60
    seconds = s % 60
    return hours, minutes, seconds
print("Hours, Minutes ,Seconds:", seconds(9000))

