

#In this chapter you’ll learn how to accept user input so your program
#can then work with it. When your program needs a name, you’ll be able
#to prompt the user for a name. When your program needs a list of names,
#you’ll be able to prompt the user for a series of names. To do this, you’ll use
#the input() function.
#You’ll also learn how to keep programs running as long as users want
#them to, so they can enter as much information as they need to; then, your
#114   Chapter 7
#program can work with that information. You’ll use Python’s while loop to
#keep programs running as long as certain conditions remain true.
#With the ability to work with user input and the ability to control how
#long your programs run, you’ll be able to write fully interactive programs.

#How the input() Function Works

'''
message = input("Tell me something, and I will repeat it back to you: ")
print(message)
'''

#Writing Clear Prompts

'''
name =  input("Please enter your name: ")
print(f"\nHello, {name}!")

#Note
#Some text editors won’t run programs that prompt the user for input. You can use these
#editors to write programs that prompt for input, but you’ll need to run these programs
#from a terminal. See “Running Python Programs from a Terminal” on page 11.


#Sometimes you’ll want to write a prompt that’s longer than one line.
#For example, you might want to tell the user why you’re asking for certain
#input. You can assign your prompt to a variable and pass that variable to the
#input() function. This allows you to build your prompt over several lines,
#then write a clean input() statement.
prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "
name = input(prompt)
print(f"\nHello, {name}!")
'''

#Using int() to Accept Numerical Input

#When you use the input() function, Python interprets everything the user
#enters as a string. Consider the following interpreter session, which asks for
#the user’s age:

'''
name = input("whats your nmae?")
age = input("How old are you? ")

print(name)
print(age)

#Another example

height = input("How tall are you, in inches? ")
height = int(height)
if height >= 48:
 print("\nYou're tall enough to ride!")
else:
 print("\nYou'll be able to ride when you're a little older.")
'''

#The Modulo Operator

#A useful tool for working with numerical information is the modulo operator (%),
#which divides one number by another number and returns the remainder:
'''
number = input("Enter a number, and I'll tell you if it's even or odd: ")
number = int(number)
if number % 2 == 0:
 print(f"\nThe number {number} is even.")
else:
 print(f"\nThe number {number} is odd.")
'''

#Introducing while Loops

#The for loop takes a collection of items and executes a block of code once
#for each item in the collection. In contrast, the while loop runs as long as, or
#while, a certain condition is true.

#The while Loop in Action
'''
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "
message = ""
while message != 'quit':
 message = input(prompt)
 print(message)
'''
'''
prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "
active = True
while active:
 message = input(prompt)
if message == 'quit':
 active = False
else:
 print(message)
 '''
 
'''
 #Using break to Exit a Loop
prompt = "\nPlease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.) "
while True:
 city = input(prompt)
 if city == 'quit':
     break
 else:
  print(f"I'd love to go to {city.title()}!")
  '''
  
 # You can use the break statement in any of Python’s loops. For example, you could use
#break to quit a for loop that’s working through a list or a dictionary.
  
# Using continue in a Loop
'''
current_number = 0

while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue  # skip even numbers
    print(current_number)
'''

#Avoiding Infinite Loops

#Every while loop needs a way to stop running so it won’t continue to run forever. For example, 
# this counting loop should count from 1 to 5:

#Using a while Loop with Lists and Dictionaries
#A for loop is effective for looping through a list, but you shouldn’t modify a list inside a for loop because Python will have trouble keeping track of
#the items in the list. To modify a list as you work through it, use a while loop.
#Using while loops with lists and dictionaries allows you to collect, store, and
#organize lots of input to examine and report on later.

#Moving Items from One List to Another

# Start with users that need to be verified,
# and an empty list to hold confirmed users.
unconfirmed_users = ['alice', 'brian', 'candace']
confirmed_users = []
# Verify each user until there are no more unconfirmed users.
# Move each verified user into the list of confirmed users.
while unconfirmed_users:
  current_user = unconfirmed_users.pop()
print(f"Verifying user: {current_user.title()}")
confirmed_users.append(current_user)
# Display all confirmed users.
print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
 print(confirmed_user.title())
 
 
# Removing All Instances of Specific Values from a List

responses = {}
# Set a flag to indicate that polling is active.
polling_active = True
#126   Chapter 7
while polling_active:
 # Prompt for the person's name and response.
 name = input("\nWhat is your name? ")
response = input("Which mountain would you like to climb someday? ")
 # Store the response in the dictionary.
responses[name] = response
 # Find out if anyone else is going to take the poll.
repeat = input("Would you like to let another person respond? (yes/ no) ")
if repeat == 'no':
 polling_active = False
# Polling is complete. Show the results.
print("\n--- Poll Results ---")
for name, response in responses.items():
 print(f"{name} would like to climb {response}.")



