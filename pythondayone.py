# p = input()   without argument input
# input method always return a string
p = input('enter your name: ')    
print(type(p))

# prashant = "Prashant" / 6  a variable is a container that holds a value( number, string, float, boolean etc.)

x, y, z = 1, 2.5, "Python"
print(x, y, z)

word = "Python"
length = len(word)
print("Length of the word:", length)

# arithmetic operators
a = 15
b = 4

print("Addition:", a + b)  

print("Subtraction:", a - b) 

print("Multiplication:", a * b)  

print("Division:", a / b) 

print("Floor Division:", a // b)  

print("Modulus:", a % b) 

print("Exponentiation:", a ** b)  

# comparison operator
a = 13
b = 33

print(a > b)
print(a < b)
print(a == b)
print(a != b)
print(a >= b)
print(a <= b)

#Logical Operators

a = True
b = False
print(a and b)
print(a or b)
print(not a)


# conditional statements
age = 20
if age >= 18:
    print("Eligible to vote.")

age = 24
if age <= 12:
    print("Travel for free.")
else:
    print("Pay for ticket.")

age = 25

if age <= 12:
    print("Child.")
elif age <= 19:
    print("Teenager.")
elif age <= 35:
    print("Young adult.")
else:
    print("Adult.")

# nested if
age = 70
is_member = True

if age >= 60:
    if is_member:
        print("30% senior discount!")
    else:
        print("20% senior discount.")
else:
    print("Not eligible for a senior discount.")

# Ternary Conditional Statement
age = 20
s = "Adult" if age >= 18 else "Minor"
print(s)


# match case
number = 2

match number:
    case 1:
        print("One")
    case 2 | 3:
        print("Two or Three")
    case _:
        print("Other number")

# for loop
n = 4
for i in range(0, n):
    print(i)

#while loop
cnt = 0
while (cnt < 3):
    cnt = cnt + 1
    print("Hello Geek")

#nested loop
for i in range(1, 5):
    for j in range(i):
        print(i, end=' ')
    print()