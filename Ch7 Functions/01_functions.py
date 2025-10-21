#------=========--------------=========-=---=-=-=--=FUNCTIONS-=-=-=-=---------=-=-=-=-=-=-=-=------=

#Definition:
#Functions allow you to break
#your programs into small parts, each of which does one specific job. You
#can call a function as many times as you want, and you can store your
#functions in separate files. By using functions, you’ll be able to write more
#efficient code that’s easier to troubleshoot and maintain and that can be
#reused in many different programs.

'''
def greet_user():
 """Display a simple greeting."""
 print("Hello!")
greet_user()

'''

#Passing Information to a Function

'''
def greet_user(username):
 """Display a simple greeting."""
 print("Hello! {username.title()}  ")
greet_user('Abdullah')
'''

#Arguments and Parameters

#In the preceding greet_user() function, we defined greet_user() to require a
#value for the variable username. Once we called the function and gave it the
#information (a person’s name), it printed the right greeting.
#The variable username in the definition of greet_user() is an example of a
#parameter, a piece of information the function needs to do its job. The value
#'jesse' in greet_user('jesse') is an example of an argument. An argument is
#a piece of information that’s passed from a function call to a function.
#When we call the function, we place the value we want the function to work
#with in parentheses. In this case the argument 'jesse' was passed to the
#function greet_user(), and the value was assigned to the parameter username.

#Passing Arguments

#Because a function definition can have multiple parameters, a function call
#may need multiple arguments. You can pass arguments to your functions
#in a number of ways. You can use positional arguments, which need to be in
#the same order the parameters were written; keyword arguments, where each
#argument consists of a variable name and a value; and lists and dictionaries
#of values. Let’s look at each of these in turn.

'''
def describe_pet(animal_type, pet_name):
 """Display information about a pet."""
 print(f"\nI have a {animal_type}.")
 print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet('hamster', 'harry')
'''

'''
def describe_pet(animal_type, pet_name):
 """Display information about a pet."""
 print(f"\nI have a {animal_type}.")
 print(f"My {animal_type}'s name is {pet_name.title()}.")
 
describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')

'''

#Order Matters in Positional Arguments
'''
def describe_pet(car_type, car_name):
 """Display information about a pet."""
 print(f"\nI have a {car_type}.")
 print(f"My {car_type}'s name is {car_name.title()}.")
describe_pet('BMW', 'harry')
'''

#Keyword Arguments

#A keyword argument is a name-value pair that you pass to a function.
'''
def describe_pet(animal_type, pet_name):
 """Display information about a pet."""
 print(f"\nI have a {animal_type}.")
 print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet(animal_type='hamster', pet_name='harry')



def describe_pet(animal_type='hamster', pet_name='harry'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")
    
def describe_pet(car_name='BMW', car_type='hamster'):
    """Display information about a pet."""
    print(f"\nI have a {car_name}.")
    print(f"{car_type} is my favourite car. {car_name.title()}.")
    
    '''
#Default Values

#When writing a function, you can define a default value for each parameter.
#If an argument for a parameter is provided in the function call, Python
##uses the argument value. If not, it uses the parameter’s default value. So
#when you define a default value for a parameter, you can exclude the corresponding argument you’d usually write in the function call. Using default
#values can simplify your function calls and clarify the ways your functions
#are typically used.
'''
def describe_pet(pet_name, animal_type='dog'):
 """Display information about a pet."""
 print(f"\nI have a {animal_type}.")
 print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet(pet_name='willie')
describe_pet('willie')
describe_pet('harry', 'hamster')
'''

#Equivalent Function Calls

#Because positional arguments, keyword arguments, and default values can
#all be used together, you’ll often have several equivalent ways to call a function. Consider the 
# following definition for describe_pet() with one default
#value provided:
#def describe_pet(pet_name, animal_type='dog'):


#Avoiding Argument Errors

#When you start to use functions, don’t be surprised if you encounter errors
#about unmatched arguments. Unmatched arguments occur when you
#provide fewer or more arguments than a function needs to do its work.
#For example, here’s what happens if we try to call describe_pet() with no
#arguments:


#Return Values

# function doesn’t always have to display its output directly. Instead, it can
#process some data and then return a value or set of values. The value the
#function returns is called a return value

'''
# Define a function that formats a full name
def get_formatted_name(first_name, last_name):
    """Return a full name, neatly formatted."""
    full_name = f"{first_name} {last_name}"
    return full_name.title()   # Return the formatted name

# Call the function outside of the function definition
musician = get_formatted_name('jimi', 'hendrix')

# Print the returned result
print(musician)

'''

#Making an Argument Optional

'''
def get_formatted_name(first_name, middle_name, last_name):
 """Return a full name, neatly formatted."""
 full_name = f"{first_name} {middle_name} {last_name}"
 return full_name.title()
musician = get_formatted_name('john', 'lee', 'hooker')
print(musician)

#This function works when given a first, middle, and last name. The
#function takes in all three parts of a name and then builds a string out of
#them. The function adds spaces where appropriate and converts the full
#name to title case:
#John Lee Hooker


#But middle names aren’t always needed, and this function as written
#would not work if you tried to call it with only a first name and a last name.
#To make the middle name optional, we can give the middle_name argument
#an empty default value and ignore the argument unless the user provides a
#value. To make get_formatted_name() work without a middle name, we set the
#default value of middle_name to an empty string and move it to the end of the
#list of parameters:


def get_formatted_name(first_name, last_name, middle_name=''):
 """Return a full name, neatly formatted."""
 if middle_name:
  full_name = f"{first_name} {middle_name} {last_name}"
 else:
  full_name = f"{first_name} {last_name}"
 return full_name.title()
musician = get_formatted_name('jimi', 'hendrix')
print(musician)
musician = get_formatted_name('john', 'hooker', 'lee')
print(musician)

'''

#Returning a Dictionary

def build_person(first_name, last_name):
 """Return a dictionary of information about a person."""
 person = {'first': first_name, 'last': last_name}
 return person
musician = build_person('jimi', 'hendrix')
print(musician)


#The function build_person() takes in a first and last name, and puts
#these values into a dictionary 1. The value of first_name is stored with the
#key 'first', and the value of last_name is stored with the key 'last'. Then,
#the entire dictionary representing the person is returned 2. The return
#value is printed 3 with the original two pieces of textual information now
#{'first': 'jimi', 'last': 'hendrix'}


#This function takes in simple textual information and puts it into a
#more meaningful data structure that lets you work with the information
#beyond just printing it. The strings 'jimi' and 'hendrix' are now labeled as
#a first name and last name. You can easily extend this function to accept
#optional values like a middle name, an age, an occupation, or any other
#information you want to store about a person

'''
def build_person(first_name, last_name, age=None):
 """Return a dictionary of information about a person."""
 person = {'first': first_name, 'last': last_name}
 if age:
  person['age'] = age
 return person
musician = build_person('jimi', 'hendrix', age=27)
print(musician)

'''

#Using a Function with a while Loop
'''
def get_formatted_name(first_name, last_name):
 """Return a full name, neatly formatted."""
 full_name = f"{first_name} {last_name}"
 return full_name.title()
# This is an infinite loop!
while True:
 print("\nPlease tell me your name:")
 f_name = input("First name: ")
 l_name = input("Last name: ")
 formatted_name = get_formatted_name(f_name, l_name)
 print(f"\nHello, {formatted_name}!")
'''

'''
def get_formatted_name(first_name, last_name):
 """Return a full name, neatly formatted."""
 full_name = f"{first_name} {last_name}"
 return full_name.title()
while True:
 print("\nPlease tell me your name:")
 print("(enter 'q' at any time to quit)")
 f_name = input("First name: ")
 if f_name == 'q':
  break
 l_name = input("Last name: ")
 if l_name == 'q':
  break
 formatted_name = get_formatted_name(f_name, l_name)
 print(f"\nHello, {formatted_name}!")
'''

#Passing a List

'''
def greet_users(names):
 """Print a simple greeting to each user in the list."""
 for name in names:
  msg = f"Hello, {name.title()}!"
 print(msg)
usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)

#We define greet_users() so it expects a list of names, which it assigns
#to the parameter names. The function loops through the list it receives and
#prints a greeting to each user. Outside of the function, we define a list of
#users and then pass the list usernames to greet_users() in the function call
'''

#Modifying a List in a Function
'''

# Start with some designs that need to be printed.
unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []
# Simulate printing each design, until none are left.
# Move each design to completed_models after printing.
while unprinted_designs:
 current_design = unprinted_designs.pop()
 print(f"Printing model: {current_design}")
 completed_models.append(current_design)
# Display all completed models.
print("\nThe following models have been printed:")
for completed_model in completed_models:
 print(completed_model)
 '''
 
# Passing an Arbitrary Number of Arguments

'''
def make_pizza(*toppings):
 """Print the list of toppings that have been requested."""
 print(toppings)
make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')
 
'''

#Storing Your Functions in Modules

#One advantage of functions is the way they separate blocks of code from
#your main program. When you use descriptive names for your functions,
#your programs become much easier to follow. You can go a step further by
#storing your functions in a separate file called a module and then importing
#that module into your main program

#Importing Specific Functions

#The module pizza is given the alias p in the import statement, but all of
#the module’s functions retain their original names. Calling the functions
#by writing p.make_pizza() is not only more concise than pizza.make_pizza(),
#but it also redirects your attention from the module name and allows you
#to focus on the descriptive names of its functions. These function names,
#which clearly tell you what each function does, are more important to the
#readability of your code than using the full module name.

