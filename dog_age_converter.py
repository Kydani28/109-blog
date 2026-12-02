
# Dog Age Converter

# Display the program title
print("---------- Dog Age Converter ----------")
print()

# Ask the user for the dog's age in human years
human_age = int(input("Enter your dog's age in human years: "))

# Calculate the age in dog years
dog_age = human_age * 7

# Display the result using an f-string
print(f"Your dog is {dog_age} years old in dog years!")
