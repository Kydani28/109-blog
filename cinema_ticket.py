
# Class 2 - Assignment 2
# The Movie Ticket Booth

# Ask for customer information
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Create the receipt function
def print_receipt(name, age):

    # Calculate ticket price based on age
    if age < 12:
        price = 5.00
        category = "Child"
    elif age < 65:
        price = 12.00
        category = "Adult"
    else:
        price = 8.00
        category = "Senior"

    # Display personalized receipt
    print("\n================================")
    print("       CINEMA TICKET BOOTH")
    print("================================")
    print(f"Customer:     {name}")
    print(f"Age:          {age}")
    print(f"Ticket Type:  {category}")
    print(f"Total Price:  ${price:.2f}")
    print("================================")
    print(f"Enjoy your movie, {name}!")
    print("================================")

# Call the function
print_receipt(name, age)
