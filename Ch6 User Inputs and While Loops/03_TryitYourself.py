#---------------------------------------------TRY IT YOURSELF--------------------------------------------
#-------------------------------------------------6-1.---------------------------------------------------
#Rental Car: Write a program that asks the user what kind of rental car they
#would like. Print a message about that car, such as “Let me see if I can find you
#a Subaru.”

# 6-1. Rental Car
# Write a program that asks the user what kind of rental car they would like.
# Print a message about that car.
'''
# --- Get User Input ---

# Prompt the user for the type of car they want.
# The input() function pauses the program and waits for the user's text,
# storing the result in the 'car_type' variable.
car_type = input("What kind of rental car would you like to drive today? ")

# --- Print Final Message ---

# Print a friendly response back to the user.
# We use an f-string (f"...") to easily insert the user's input (car_type) into the message.
# The .title() method ensures the car type is properly capitalized (e.g., 'subaru' becomes 'Subaru').
print(f"\nLet me see if I can find you a {car_type.title()}.")
'''

#-------------------------------------------------6-2.---------------------------------------------------
# Restaurant Seating: Write a program that asks the user how many people
#are in their dinner group. If the answer is more than eight, print a message saying they’ll have to
# wait for a table. Otherwise, report that their table is ready.

'''
# Asks the user for the number of people in their dinner group and determines
# if they need to wait for a table based on a maximum capacity of 8.

# --- Get User Input and Convert Type ---

party_size_str = input("How many people are in your dinner group today? ")

try:
    # Try to convert to integer
    party_size = int(party_size_str)

    # Check for valid number
    if party_size <= 0:
        print("Please enter a number greater than 0.")
    elif party_size > 8:
        print(f"\nWe apologize, but for a group of {party_size} people, you will have to wait for a table.")
    else:
        print(f"\nGreat! Your table for {party_size} is ready. Follow me, please!")

except ValueError:
    # Handle case where input is not an integer
    print("Sorry, that was not a valid number. Please enter a whole number.")


'''

#-------------------------------------------------6-3.---------------------------------------------------
# Multiples of Ten: Ask the user for a number, and then report whether the
#number is a multiple of 10 or not.

# Multiples of Ten
# Ask the user for a number and check if it is a multiple of 10.

# --- Get User Input ---
'''
number_str = input("Enter a number: ")

try:
    # Convert input to integer
    number = int(number_str)

    # --- Check if multiple of 10 ---
    if number % 10 == 0:
        print(f"\nYes! {number} is a multiple of 10.")
    else:
        print(f"\nNo, {number} is not a multiple of 10.")

except ValueError:
    # Handle invalid input
    print("That is not a valid number. Please enter a whole number.")
'''

#------------------------------------------------6-4.-------------------------------------------------
# Pizza Toppings: Write a loop that prompts the user to enter a series of
#pizza toppings until they enter a 'quit' value. As they enter each topping, print
#a message saying you’ll add that topping to their pizza.

'''
# Pizza Toppings

print("Enter pizza toppings one by one.")
print("Type 'quit' when you are finished.\n")

while True:
    topping = input("Enter a topping: ")

    if topping.lower() == 'quit':
        print("\nGreat! We’ll start making your pizza now 🍕")
        break
    else:
        print(f"Adding {topping} to your pizza.")
'''
        


#------------------------------------------------6-5.-------------------------------------------------
# Movie Tickets: A movie theater charges different ticket prices depending on
#a person’s age. If a person is under the age of 3, the ticket is free; if they are
#between 3 and 12, the ticket is $10; and if they are over age 12, the ticket is
#$15. Write a loop in which you ask users their age, and then tell them the cost
#of their movie ticket.
'''
# 7-5. Movie Tickets
# A loop that asks for the user's age and tells them the cost of their ticket.

print("Welcome to the movie theater!")
print("Type 'quit' anytime to stop.\n")

# Start an infinite loop so we can keep asking until the user quits
while True:
    # Ask the user for their age
    age_input = input("Please enter your age: ")

    # Check if the user wants to quit
    if age_input.lower() == 'quit':
        print("Thank you for visiting the theater. Enjoy your day!")
        break  # exit the loop

    try:
        # Convert the input into an integer (whole number)
        age = int(age_input)

        # Check the age and determine ticket price
        if age < 3:
            print("Your ticket is free!\n")
        elif age <= 12:
            print("Your ticket price is $10.\n")
        else:
            print("Your ticket price is $15.\n")

    except ValueError:
        # Handle the case where the input wasn't a number
        print("Please enter a valid number for age, or 'quit' to exit.\n")

'''
#------------------------------------------------6-6.-------------------------------------------------- 
# Three Exits: Write different versions of either Exercise 7-4 or 7-5 that do
#each of the following at least once:
#• Use an active variable to control how long the loop runs.
# Use a break statement to exit the loop when the user enters a 'quit' value.

'''
# Movie Tickets - Version 1
# Exit loop using a conditional test in the while statement

print("Type 'quit' to stop anytime.\n")

# Ask for the first input before entering the loop
age_input = input("Enter your age (or 'quit'): ")

# The loop continues only if the user did not type 'quit'
while age_input.lower() != 'quit':
    # Convert input to an integer
    try:
        age = int(age_input)  # change string to number

        # Ticket price logic
        if age < 3:
            print("Your ticket is free!\n")
        elif age <= 12:
            print("Your ticket costs $10.\n")
        else:
            print("Your ticket costs $15.\n")
    except ValueError:
        # Handle invalid input
        print("Please enter a valid number for age.\n")

    # Ask again at the end of the loop
    age_input = input("Enter your age (or 'quit'): ")

print("Goodbye!")
'''

#------------------------------------------------6-7.------------------------------------------------- 
# Infinity: Write a loop that never ends, and run it. (To end the loop, press
#CTRL-C or close the window displaying the output.)

'''
# 7-7. Infinity
# Example of a loop that never ends

# Start an infinite loop
while True:  
    # Print a message over and over
    print("This loop will run forever! Press CTRL+C to stop.")
    
    '''
    
#----------------------------------------6-8.-----------------------------------------------------------
#Deli: Make a list called sandwich_orders and fill it with the names of various
#sandwiches. Then make an empty list called finished_sandwiches. Loop through
#the list of sandwich orders and print a message for each order, such as I made
#your tuna sandwich. As each sandwich is made, move it to the list of finished
#sandwiches. After all the sandwiches have been made, print a message listing
#each sandwich that was made.

# Manage sandwich orders and track finished sandwiches
# Create a list of sandwich orders (these are the sandwiches customers want)

'''
Sandwich_orders = ['tuna', 'ham', 'pastrami', 'turkey', 'veggie', 'pastrami', 'chicken', 'pastrami']

# Create an empty list to store finished sandwiches
finished_sandwiches = []

# Loop through the sandwich_orders list until it becomes empty
while Sandwich_orders:
# Remove the first sandwich from the list (simulating making it)
    current_sandwiches = Sandwich_orders.pop(0)

# Print a message that the sandwich is being made

print(f"I made your {current_sandwiches} sandwich.")

# Add the made sandwich to the finished_sandwiches list

finished_sandwiches.append(current_sandwiches)

# After all sandwiches are made, print a summary
print("\nAll sandwiches are made. Here are the finished sandwiches:")

for sandwich in finished_sandwiches:
    print(f"- {sandwich.title()} sandwich.") 

'''

#----------------------------------------6-9.-----------------------------------------------------------
#No Pastrami: Using the list sandwich_orders from Exercise 7-8, make sure
##the sandwich 'pastrami' appears in the list at least three times. Add code
#near the beginning of your program to print a message saying the deli has
#run out of pastrami, and then use a while loop to remove all occurrences of
#'pastrami' from sandwich_orders. Make sure no pastrami sandwiches end up
#in finished_sandwiches.

# The deli has run out of pastrami, so we must remove it from all orders.
# --- Step 1: Create the list of sandwich orders ---
# This list includes several types of sandwiches and at least 3 "pastrami"

'''
sandwich_orders = ['tuna', 'ham', 'pastrami', 'turkey', 'veggie', 'pastrami', 'chicken', 'pastrami']

# Create an empty list to store finished sandwiches
finished_sandwiches = []

# --- Step 2: Print message about pastrami ---
print("Sorry,we have run out of pastrami tooday.\n")

# --- Step 3: Remove all occurrences of "pastrami" from sandwich_orders ---
# Keep removing "pastrami" until none are left

while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")
    
# --- Step 4: Process the remaining orders ---

while sandwich_orders:
    current_sandwich = sandwich_orders.pop(0)
    
# Print a message for each sandwich being made

print(f"I made your {current_sandwich} sandwich.")

# Add the finished sandwich to the finished_sandwiches list
finished_sandwiches.append(current_sandwich)

# --- Step 5: Print summary of finished sandwiches ---

print("\nAll sandwiches have been made (excluding pastrami):")

for sandwich in finished_sandwiches:
    print(f"- {sandwich.title()} sandwich.")
    
'''

#----------------------------------------6-10.------------------------------------------------------
#Dream Vacation: Write a program that polls users about their dream vacation. Write a prompt similar to 
# would you go? Include a block of code that prints the results of the poll.
    
# A program that polls users about their dream vacation.
# --- Step 1: Create a dictionary to store responses ---

responses = {}

# --- Step 2: Use an active variable to keep polling until users are done ---

polling_active = True

# --- Step 3: Start the loop to ask each user --

while polling_active:
    #Ask for the users name 
    
    name = input("\nWhat is your name? ")
    
     # Ask where they would like to go for their dream vacation
     
    vacation = input("\nIf you could visit one place in the world for your dream location,where would you go?") 
     
      # Store the response in the dictionary (key = name, value = vacation)
    responses[name] = vacation
    
    # Ask if another person would like to take the poll
    repeat = input("Would you like to let another person take the poll? (yes / no) ")
    if repeat.lower () == 'no':
        polling_active =  False
    # --- Step 4: Print the poll results ---
    
    print("\n--- Poll results ---")
    
    for name,vacation in responses.items():
        print(f"{name} Would would you like to visit {vacation.title()}.")
        

