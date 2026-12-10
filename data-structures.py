# Example 1 
my_list = [10, 20, 30, 40, 50] # List of integers

print(my_list)

# Example 2
fruits = ["apple", "bannana", "cherry"]
#.          [0]       [1]         [2]       Positions in the List
#.         [-3]       [-2]       [-1]       Positions in the List (Backwards){The last element will always be -1}

print(fruits) # Printing all elements

print(fruits[0]) # apple
print(fruits[1]) # bannana
print(fruits[2]) # cherry

print(fruits[-1]) # cherry 
print(fruits[-2]) # bannana
print(fruits[-3]) # apple

# Slicing list 
print(fruits[0:2]) # Items from index 0 up to 2 (but not including 2)
print(fruits[:2]) # First two elements
print(fruits[1:]) # From first element to last

# List length
print(len(fruits))

# Adding length (append)
fruits.append("mango") # Adds to the end 
print(fruits)

fruits.insert(1, "kiwi") # Insert at index 1 
print(fruits) # ['apple', 'kiwi', 'bannana', 'cherry', 'mango']

# Update lists
fruits[1] = "watermelon"
print(fruits)

# Remove items
del fruits[1] # Removes items from index
print(fruits)

fruits.remove("blue berry") # Removes by value
print(fruits)

fruits.pop() # Removes the last item
print(fruits)

# ----- Tuples -----
print("\n-- TUPLES --\n")

my_tuple = ("apple", "banana", "cherry")
print(my_tuple)

print(my_tuple[1]) # banana

# Example 2
new_tuple = ("watermelon",) # tuple with 1 value, dont forget the comma
print(new_tuple)
print(type(new_tuple))

# ----- Sets -----
print("\n-- SETS --\n")

fruits = {"apple", "banana", "cherry", "banana"} # Duplicate "banana" is ignored
print(fruits)

fruits.add("mango") # Add item
print(fruits)

fruits.update(["kiwi", "orange"]) # update item
print(fruits)

fruits.discard("mango") # remove item
print(fruits)
