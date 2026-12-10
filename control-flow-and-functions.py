print("----- if/elif/else -----\n")

# Example 1 
money = 7

if money >= 10:
    print("You can buy a coffee")
else:
    print("Not enough money for coffee")

# Example 2
age = int(input("Enter your age: "))

if age >= 18:
    print("You are elegible to vote")
else:
    print("You are too young to vote")

# Example 3
score = int(input("Enter score: "))

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")

# Example 3 : Mini Challange 
score = int(input("Enter your score: "))

# Example 4 : Strings
# Notes: == : Compare 

secrete_word = "python"

user_guess = input("Guess the secrete word: ")

if user_guess == secrete_word:
    print("You got it")
else:
    print("Try again")


"""
Example 1:
if user_guess == secret_word or user_guess == "PYTHON":
    print("You got it")
else:
    print("Try again")

Example 2:
if user_guess == secret_word or user_guess == secret_word.upper():
    print("You got it")
else:
    print("Try again")
"""

# ----- Functions -----
print("\n-- functions --\n")

# Example 1 
def say_hello():
    print("hello there, welcome to python")

say_hello() # call the functions 
say_hello() # call the funcltions

# Example 2 
def say_hi(name):
    print(f"Hello {name}")

say_hi("Kydani")

# Example 3 
def say_welcome(username="james bond"):
    print(f"Hello {username} to python")

say_welcome("Angela")

# Example 4 
def print_full_name(first_name, last_name):
    print(f"Hello {first_name} {last_name}")

print_full_name("Bruce", "Wayne")

# Example 5 
# Define the function 
def print_course_information(course_name, proffesor_name):
    print("********************************************")
    print(f"The course {course_name} is taught by {proffesor_name}")
    print("********************************************")

# getting the values using the fumction input() from python.
course = input("Enter the course name: ")
proffesor = input("Enter the proffesor name: ")

# Calling the function and sending the 2 args.
print_course_information(course, proffesor)
