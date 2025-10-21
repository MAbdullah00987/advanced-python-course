

#----------------------------------------------4-1.--------------------------------------------- 
#Conditional Tests: Write a series of conditional tests. Print a statement
#describing each test and your prediction for the results of each test. Your code
#should look something like this:
#car = 'subaru'
#print("Is car == 'subaru'? I predict True.")
#print(car == 'subaru')
#print("\nIs car == 'audi'? I predict False.")
#print(car == 'audi')
#• Look closely at your results, and make sure you understand why each line
#evaluates to True or False.
#• Create at least 10 tests. Have at least 5 tests evaluate to True and another
#5 tests evaluate to False.
#===============================================================================================

'''
#Create a variable to hold a car brand
car = 'Mclaren'

#Create a variable to hold an image 
age = 30

#Create a variable to hold a name
name = 'Mirza'

#Create a variable to hola a boolian image
is_active = True

#----------------------------- Test 1 (True) ------------------------------
#Print the test description and description
print("Is car == 'Mclaren' ? I Predict True.")
#Print the result of conditional test
print(car == 'Mclaren')
#A blank line for spacing
print("\n")

#-----------------------------Test 2 (False) ------------------------------
#print the test descrition and prediction
print("Is car == 'audi' ? I predict False.")
#print the result of conditional test
print(car == 'audi')
#A blank line for Spacing
print("\n")

#------------------------------Test 3 (True) -------------------------------
#print the test description and prediction
print("I age != 25? I predict True.")
#Print the result result of conditional test
print(age!= 25)
#A blank line for Spacing
print("\n")

#------------------------------Test 4 (False) -------------------------------
#print the test description and prediction
print("Is age < 30 ? I predict False")
#print the result of conditional test
print('j' in name.lower())
#A blank line for spacing
print("\n")

#-------------------------------Test 5 (True) --------------------------------
#print the test description and prediction
print("Is 'j' in name.lower()? I Predict True")
#print the result of conditional test
print('j' in name.lower())
#A blank line for spacing
print("\n")

#-------------------------------Test 6 (False) --------------------------------
#print the test description and prediction
print("Is 'x' in name? I predict False ")
#print the result of conditional test
print('x' in name)
#A black line for spacing
print("\n")


#-------------------------------Test 7 (True) --------------------------------
#print the test description and prediction
print("Is age >= 30? I predict True.")
#print the result of conditional test
print (age>=30)
#A blank line for spacing
print("\n")

#-------------------------------Test 8 (True) --------------------------------
#print the test description and prediction
print("Is age <= 29? I predict False.")
#print the result of conditional test
print(age<= 29)
#A blank line For spacing
print("\n")


#-------------------------------Test 9 (False) --------------------------------
#print the test description and prediction
print("Is is_active == True? I predict True.")
# Print the result of the conditional test
print(is_active == True)
# A blank line for spacing
print("\n")


#-------------------------------Test 10 (True) --------------------------------
# Print the test description and the prediction
print("Is not is_active? I predict False.")
# Print the result of the conditional test
print(not is_active)
# A blank line for spacing
print("\n")

'''

#------------------------------------------------4-2.----------------------------------------
#More Conditional Tests: You don’t have to limit the number of tests you create to 10. If you want to try more comparisons, write more tests and add them
#to conditional_tests.py. Have at least one True and one False result for each of
#the following:
#• Tests for equality and inequality with strings
#• Tests using the lower() method
#• Numerical tests involving equality and inequality, greater than and less
#than, greater than or equal to, and less than or equal to
#• Tests using the and keyword and the or keyword
#• Test whether an item is in a list
#• Test whether an item is not in a list

'''
# Create variable for tests
Car = 'Honda'
age = 25
toppings = ['Pepproni','mushrooms','onions']

#---------------------------------------------------------------------------------------------
# Test For Equality and Inequality with strings
#---------------------------------------------------------------------------------------------

print("Test For Equality and inequalty with strings:")
print(f"Is car == 'Honda'? I predict True. ")
print(Car == 'Honda')
print("\nIs car == 'Toyota' I predict False. ")
print(Car == 'Toyota')

#---------------------------------------------------------------------------------------------
#Test using the lower() method
#---------------------------------------------------------------------------------------------

print(f"\nTests using lower method:")
print(f"Is Car.lower() == 'Honda' ? I predict True.")
print(Car.lower() == 'Honda')
print(f"\nIs Car.lower() == 'audi' ? I predict False.")
print(Car.lower() == 'audi')

#---------------------------------------------------------------------------------------------
#Numerical Tests
#---------------------------------------------------------------------------------------------

print("\nNuerical Test:")
print(f"\nIs age == 25? I predict True")
print(age == 25)
print(f"\nIs age != 30? I predict True")
print(age == 30)
print(f"\nIs age >  20? I predict True")
print(age > 20)
print(f"\nIs age <  20? I predict False")
print(age < 20)
print(f"\nIs age >=  25? I predict True")
print(age >=25)
print(f"\nIs age <=  20? I predict False")
print(age <= 20)

#---------------------------------------------------------------------------------------------
#Test using 'and' and 'or' keywords 
#---------------------------------------------------------------------------------------------

print(f"\nTest using And and Or keywords:")
print(f"\nIs age > 20 and age > 30 I predict True")
print(age > 20 and age > 30)
print(f"\nIs age > 20 and age > 30 I predict False")
print(age > 30 and age < 40)
print(f"\nIs age == 25 or age == 30? I predict True")
print(age == 25 or age == 30)
print(f"\nIs age == 20 and or == 30 I predict False")
print(age == 20 and age == 30)

#---------------------------------------------------------------------------------------------
#Test whether an item in a list
#---------------------------------------------------------------------------------------------

print(f"\nTEst for items in a list: ")
print(f"Is 'Pepproni' in toppings? I predict True")
print('pepproni' in toppings)
print(f"Is 'Olives' in toppings? I predict False")
print('Oluves' in toppings)

#---------------------------------------------------------------------------------------------
#Test whether an item is not in a list
#---------------------------------------------------------------------------------------------

print(f"\nTEst for items is not in a list: ")
print(f"Is 'Cheese' is not in toppings? I predict True")
print('Cheese' not in toppings)
print(f"Is 'Onions' is not in toppings? I predict False")
print('Onions' not in toppings)

'''

#----------------------------------------4-3---------------------------------------------------.
#Alien Colors #1: Imagine an alien was just shot down in a game. Create a
#variable called alien_color and assign it a value of 'green', 'yellow', or 'red'.
#• Write an if statement to test whether the alien’s color is green. If it is, print
#a message that the player just earned 5 points.
#• Write one version of this program that passes the if test and another that
#fails. (The version that fails will have no output.)
#----------------------------------------------------------------------------------------------

'''
#write a variable called alien_color and assign it a value of 'green', 'yellow'
Alion_color = 'green'

#• Write an if statement to test whether the alien’s color is green. If it is, print
#a message that the player just earned 5 points.
if Alion_color == 'green':
    print(f"The player had earned 5 pooints")

#• Write one version of this program that passes the if test and another that
#fails. (The version that fails will have no output.)
Alion_color = 'yellow'
if Alion_color == 'green':
    print(f"You just earned 5 points")
    '''
#----------------------------------------4-4---------------------------------------------------.
#Alien Colors #2: Choose a color for an alien as you did in Exercise 5-3,
#and write an if-else chain.
#• If the alien’s color is green, print a statement that the player just earned 5
#points for shooting the alien.
#• If the alien’s color isn’t green, print a statement that the player just earned
#10 points.
#• Write one version of this program that runs the if block and another that
#runs the else block.
#----------------------------------------------------------------------------------------------
'''
Alien_Color = 'green'  # Assign the alien's color to 'green'

if Alien_Color == 'green':  # Check if the alien's color is green
    print("You had just earned 5 points")  # If true, print that the player earned 5 points

else:  # If the alien's color is not green
    print("The player just earned 10 points")  # Print that the player earned 10 points
    '''

#---------------------------------------4-5----------------------------------------------------.
#Alien Colors #3: Turn your if-else chain from Exercise 5-4 into an if-elifelse chain.
#• If the alien is green, print a message that the player earned 5 points.
#• If the alien is yellow, print a message that the player earned 10 points.
#• If the alien is red, print a message that the player earned 15 points.
#• Write three versions of this program, making sure each message is printed
#for the appropriate color alien.
#----------------------------------------------------------------------------------------------
'''
Alien_Color = 'green'  # Assign the alien's color to 'green'

if Alien_Color == 'green':  # Check if the alien's color is green
    print("The player just earned 5 points")  # Print message for green alien
elif Alien_Color == 'yellow':  # Check if the alien's color is yellow
    print("The player just earned 10 points")  # Print message for yellow alien
else:  # If the alien's color is neither green nor yellow (must be red)
    print("The player just earned 15 points")  # Print message for red alien
    '''

##-------------------------------------4-6------------------------------------------------------.
#Stages of Life: Write an if-elif-else chain that determines a person’s stage
#of life. Set a value for the variable age, and then:
#• If the person is less than 2 years old, print a message that the person is
#a baby.
#• If the person is at least 2 years old but less than 4, print a message that the
#person is a toddler.
#• If the person is at least 4 years old but less than 13, print a message that
#the person is a kid.
#• If the person is at least 13 years old but less than 20, print a message that
#the person is a teenager.
#• If the person is at least 20 years old but less than 65, print a message that
#the person is an adult.
#• If the person is age 65 or older, print a message that the person is an elder
#----------------------------------------------------------------------------------------------
'''
person_age = 12  # Set the person's age

if person_age < 2:  # Check if the person is less than 2 years old
    print("The person is a baby")  # Print message for baby
elif person_age < 4:  # Check if the person is at least 2 but less than 4
    print("The person is todler")  # Print message for toddler
elif person_age < 13:  # Check if the person is at least 4 but less than 13
    print("The person is a kid")  # Print message for kid
elif person_age < 20:  # Check if the person is at least 13 but less than 20
    print("The person is a teenage")  # Print message for teenager
elif person_age < 65:  # Check if the person is at least 20 but less than 65
    print("The person is an adult ")  # Print message for adult
else:  # If the person is 65 or older
    print("The person is an elder")  # Print message for elder
'''
#--------------------------------------4-7------------------------------------------------------.
#Favorite Fruit: Make a list of your favorite fruits, and then write a series of
#independent if statements that check for certain fruits in your list.
#• Make a list of your three favorite fruits and call it favorite_fruits.
#• Write five if statements. Each should check whether a certain kind of fruit
#is in your list. If the fruit is in your list, the if block should print a statement,
#such as You really like bananas!
#----------------------------------------------------------------------------------------------
'''
# Create a list of three of your favorite fruits
favourite_fruits = ['Mangoes','Orange','Strawberry']

# Check if 'apple' is in the list. This condition is True.
if 'Mangoes' in favourite_fruits:
     # If the condition is True, print this message.
    print(f"Mangoes aren’t just a fruit to me—they’re pure sunshine wrapped in sweetness.")
    
    # Check if 'apple' is in the list. This condition is True.
if 'Orange' in favourite_fruits:
     # If the condition is True, print this message.
    print(f"Oranges are my burst of happiness—sweet, tangy,and full of sunshine in every bite")
    
    # Check if 'apple' is in the list. This condition is True.
if 'apple' in favourite_fruits:
     # If the condition is True, print this message.
    print(f"The apple is not in my list")
    # Check if 'apple' is in the list. This condition is True.
else:
     # If the condition is True, print this message.
    print(f"Strawberries are my little hearts of joy—sweet, tender, and full of love in every bite.")
    
    '''
    
#---------------------------------------------4-8.--------------------------------------------
#Hello Admin: Make a list of five or more usernames, including the name
#'admin'. Imagine you are writing code that will print a greeting to each user
#after they log in to a website. Loop through the list, and print a greeting to
#each user.
#• If the username is 'admin', print a special greeting, such as Hello admin,
#would you like to see a status report?
#• Otherwise, print a generic greeting, such as Hello Jaden, thank you for
#logging in again.
#----------------------------------------------------------------------------------------------

'''
Usernames_list = ['aice','bob','admin','charlie','diana']

# Start a for loop to iterate through each username in the list.

for username in Usernames_list:
    #check if the current username is in admin
    if username == 'admin':
        #if  a username is admin print a special greetings
        print(f"Would you like to see a status report")
        #If the curent name is not username
    else:
        # Print a generic greeting for other users.
        # Use an f-string to include the specific username in the message.
        print(f"Hello, {Usernames_list}, thankyou for logging in again")
        
    '''

#---------------------------------------------4-9----------------------------------------------.
#No Users: Add an if test to hello_admin.py to make sure the list of users is
#not empty.
#• If the list is empty, print the message We need to find some users!
#• Remove all of the usernames from your list, and make sure the correct message is printed.
#----------------------------------------------------------------------------------------------
'''
#List with Users
# Create a list of users, including 'admin'.

usernames = ['Alice','Bob','Alice','Charlie','Diana']

# Check if the list of usernames is not empty.
# An empty list evaluates to False in a conditional test.
if usernames:
    # If the list is not empty, loop through each username.
    for username in usernames :
        #if the current username is admin
        if username == 'admin':
              # If it's the admin, print a special greeting.
            print("Hello admin, would you like to see a status report?")
# If the user is not the admin.
else:
            # Print a generic greeting for other users.
            print(f"Hello {usernames}, thank you for logging in again.")
# If the list is empty, this block will not be executed.


print(f"\nWe need to find some users!")

#Empty list

# Create an empty list of users.
Usernames = []

# Check if the list of usernames is not empty.
# An empty list evaluates to False, so the 'else' block will be executed.

if usernames:
    # This entire block is skipped.
    for username in usernames:
        if username == 'admin':
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {username}, thank you for logging in again.")
# Since the 'if' condition was False, this 'else' block is executed.
else:
    # Print the message that there are no users.
    print("We need to find some users!")
    
'''
#----------------------------------------------4-10--------------------------------------------.
#Checking Usernames: Do the following to create a program that simulates
#how websites ensure that everyone has a unique username.
#• Make a list of five or more usernames called current_users.
#• Make another list of five usernames called new_users. Make sure one or
#two of the new usernames are also in the current_users list.
#• Loop through the new_users list to see if each new username has already
#been used. If it has, print a message that the person will need to enter a
#new username. If a username has not been used, print a message saying
#that the username is available.
#• Make sure your comparison is case insensitive. If 'John' has been used,
#'JOHN' should not be accepted. (To do this, you’ll need to make a copy of
#current_users containing the lowercase versions of all existing users.)
#----------------------------------------------------------------------------------------------
# A better version using a set for efficiency

'''
# Define current and new usernames
current_users = ['alice', 'bob', 'toby', 'tommy', 'john']
new_users = ['eddy', 'james', 'bob', 'ghost', 'tommy']

# Create a set of lowercase current users for fast lookups
current_users_set = {user.lower() for user in current_users}

# Loop through the new users and check for availability
for new_user in new_users:
    if new_user.lower() in current_users_set:
        print(f"Sorry, the username '{new_user}' is already taken. Please enter a new username.")
    else:
        print(f"The username '{new_user}' is available!")

     '''

#----------------------------------------------4-11-------------------------------------------.
#Ordinal Numbers: Ordinal numbers indicate their position in a list, such as
#1st or 2nd. Most ordinal numbers end in th, except 1, 2, and 3.
#• Store the numbers 1 through 9 in a list.
#• Loop through the list.
#• Use an if-elif-else chain inside the loop to print the proper ordinal ending
#for each number. Your output should read "1st 2nd 3rd 4th 5th 6th 7th
#8th 9th", and each result should be on a separate line.
#---------------------------------------------------------------------------------------------    

# Create a list of numbers from 1 to 9.
numbers_list = [1,2,3,4,5,6,7,8,9]

# Begin a for loop to iterate through each number in the list.
# The variable 'number' will temporarily hold each value as the loop runs.
for number in numbers_list:
     # Check if the current number is 1.
 if number == 1:
      # If it is, print the number with "st" appended.
  print(f"{number}st")
   # Check if the current number is 2.
 elif number == 2:
      # If it is, print the number with "nd" appended.
  print(f"{number}nd")
   # Check if the current number is 3.
 elif number == 3:
      # If it is, print the number with "rd" appended.
  print(f"{number}rd")
   
 else:
  print(f"{number}th")
     
     
     
     
     
#-------------------------------------------------4-12.---------------------------------------
 #    Styling if Statements: Review the programs you wrote in this chapter, and
#make sure you styled your conditional tests appropriately.
#---------------------------------------------------------------------------------------------

#Example 1

'''
# Create a list of numbers from 1 to 9.
numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Begin a for loop to iterate through each number in the list.
# The variable 'number' will temporarily hold each value as the loop runs.
for number in numbers_list:
    # Check if the current number is 1.
    if number == 1:
        # If it is, print the number with "st" appended.
        print(f"{number}st")
    # Check if the current number is 2.
    elif number == 2:
        # If it is, print the number with "nd" appended.
        print(f"{number}nd")
    # Check if the current number is 3.
    elif number == 3:
        # If it is, print the number with "rd" appended.
        print(f"{number}rd")
    else:
        # For all other numbers, print the number with "th".
        print(f"{number}th")
'''

#Example 2
'''
# The original variable plus more details for a complex test
car_make = 'Honda'
car_model = 'Civic'
car_year = 2024
is_new = True

# An if-elif-else chain to check for multiple, specific conditions
# The first test checks for a specific make AND a specific year.
if car_make.lower() == 'honda' and car_year >= 2020 and is_new:
    print("This is a modern Honda, and it's brand new!")
    print(f"Details: {car_make} {car_model}, {car_year}")

# The second test checks if the car is a Toyota OR a Ford.
elif car_make.lower() == 'toyota' or car_make.lower() == 'ford':
    print("This is a common, reliable brand.")

# The final test handles all other cases.
else:
    print("This is a different brand or an older car.")
'''
#Example 3

alien_color = 'red'

if alien_color == 'green':
    print("The player just earned 5 points.")
elif alien_color == 'yellow':
    print("The player just earned 10 points.")
else:
    print("The player just earned 15 points.")


#-------------------------------------------------4-13.---------------------------------------
# Your Ideas: At this point, you’re a more capable programmer than you
#were when you started this book. Now that you have a better sense of how
#real-world situations are modeled in programs, you might be thinking of some
#problems you could solve with your own programs. Record any new ideas you
#have about problems you might want to solve as your programming skills continue to improve. Consider games you might want to write, datasets you might
#want to explore, and web applications you’d like to create.
#----------------------------------------------------------------------------------------------

        




    
    
