# 1. Creating variables

age = 18              # integer (whole number)
height = 5.6          # float (decimal number)
name = "Student"      # string (text)
is_active = True      # boolean (True or False

# 2. Printing values and their types

print(age)
print(type(age))      # shows the type of age
print(height)
print(type(height))   # shows the type of height
print(name)
print(type(name))     # shows the type of name
print(is_active)
print(type(is_active))  # shows the type of is_active
print()  # empty line

# 3. Simple arithmetic operations

total = age + 2
print("Age after 2 years:", total)
half_height = height / 2
print("Half of height:", half_height)
print()

# 4. Taking input from user

num1 = input("Enter a number: ")     # input is always a string
num2 = input("Enter another number: ")

# 5. Converting input to numbers

try:
    num1 = int(num1)     # convert string to integer
    num2 = float(num2)   # convert string to float
    result = num1 + num2
    print("Sum:", result)
except:
    # runs if input is not a number
    print("Please enter only numbers!")
print()

# 6. Joining text and numbers

print("My age is", age)        # comma joins text and number
print("My height is", height)
print()

# 7. Dynamic typing in Python

value = 10
print(value, type(value))
value = "Hello"
print(value, type(value))
value = 10.5
print(value, type(value))
print()
print("Program finished!")
