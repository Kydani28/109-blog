print('Hello world from Python') # String
print(72) # Interger (int)
print(9.99) # Float
print(True) # Boolean (bool)

# comment goes here 

# This is how you do multi
"""
    docstring
    This is 
    a
    multi line comment
"""

# Variables 
name = "Kydani" 
last_name = "Chaparro"
age = 42
attended_class = True
PI = 3.1416 # (PI) Const
ZIP_NUMBER = 1234

print(name)
print(PI)

# Concatenation (putting things together)
print("My name is " + name + " and I am" + str(age) + " years old")

# f-strings
print(f"My name is {name} and I am {age} years old")

# Data types with Type()
print(type(name)) # <class 'str'> 
print(type(72)) # <class 'int'>
print(type(24.99)) # <class 'float'>
print(type(False)) # <class 'bool'>

print("\nhere a new line")

# input()
value1 = int(input("Enter the first value: "))
value2 = int(input("Enter the second value: "))

# CLI = Command Line Intarce

print(value1 + value2) #addition

# OPTION 1: value1 = int(input("Enter the first value: "))
# OPTION 2: print(int(value1) + int(value2)) # addition

print(f"Addition value1 + value2 = {value1 + value2}") # addtion 
print(f"Subtraction value1 - value2 = {value1 - value2}") # Subtraction