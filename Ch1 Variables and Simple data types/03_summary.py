

#1. Variables
'''
Definition: A variable is a label or a name that you give to a value. Think of it as a 
container that holds information. When you use the variable's name, Python retrieves the
value stored in that container.

#Logic: 
# The logic is simple: a variable links a name to a piece of data in your computer's 
memory. When you assign a value to a variable, Python stores the value and creates a 
reference to it using the name you provided. When you use that name later in your code, 
Python follows the reference to retrieve the stored value.

'''
'''
#Examples:

#Assigning a string:
greeting = "Hello, world!"

#Assigning an integer:
age = 30

#Assigning a float:
pi = 3.14159

#Assigning a boolean:
is_sunny = True

#Assigning a list:
fruits = ["apple", "banana", "cherry"]

print(greeting,age,pi,is_sunny,fruits)
'''

#2. Naming and Using Variables
'''
Definition: Variable names should be descriptive and follow specific rules. They can
contain letters, numbers, and underscores but cannot start with a number.

Logic: Descriptive names make your code readable and understandable. If you use a
name like x for a user's age, it's not clear what x represents. Using a name like user_age
makes the code's purpose obvious.

#Examples:

#Good name:
number_of_users = 100

#Bad name (unclear):
n = 100

#Good name:
total_score_per_level = 5000

#Bad name (starts with a number):
#2nd_place = "Jane"

#Good name (uses underscores):
player_1_score = 150


'''

#3. Avoiding Name Errors When Using Variables
'''
Definition: A "NameError" occurs when you try to use a variable that hasn't been defined yet.
Python doesn't know what the variable name refers to.

Logic: Python executes code from top to bottom. It must see the line where you assign a value
to a variable before it can recognize and use that variable's name.


#Examples:

#NameError:
#print(city)
#city = "New York"

#Correct code:
city = "New York"
print(city)

#NameError (typo):
#country = "USA"
#print(contry)

#Correct code:
country = "USA"
print(country)

#Correct code with multiple variables:
first = "John"
last = "Doe"
full = f"{first} {last}"
print(full)
'''

#4. Variables Are Labels

'''
Definition: A variable is not the data itself but a label that points to the data. If you
assign a new value to a variable, you are simply reassigning the label to a new piece of 
data. The old data is no longer referenced by that variable.

Logic: Think of it like this: x = 5 means the label x points to the number 5. If you then 
say x = 10, the label x now points to the number 10. The number 5 still exists in memory 
but is no longer "labeled" by x.


#Examples:

#Simple reassignment:
x = 5
x = 10

#Reassignment with different data types:
item = "book"
item = 15

y = x (two labels, one value):
x = "Python"
y = x

#Changing one variable doesn't affect the other:
x = "Python"
y = x
x = "Java"
print(y) # Output: Python

#Reassigning a complex type:
my_list = [1, 2, 3]
my_list = [4, 5, 6]

'''

#5. Strings

'''
Definition: A string is a sequence of characters. It is used to store text. In Python,
strings are enclosed in either single quotes (') or double quotes (").

Logic: Strings are a fundamental data type for handling text. Python treats anything within
quotes as text data, whether it's a single letter, a sentence, or a long document.


#Examples:

#Single quotes:
phrase = 'Hello world'

#Double quotes:
sentence = "I am learning Python."

#Quotes within a string (using different types):
quote = 'He said, "Hello!"'

#Multi-line string (using triple quotes):
long_text = """This is a multi-line string."""

#Empty string:
empty = ''

'''

#6. Changing Case in a String with Methods

'''
Definition: Strings in Python have built-in methods (functions) that allow you to change
their case. Common methods include .lower(), .upper(), and .title().

Logic: These methods don't change the original string; they return a new string with the 
case modified. This is because strings are immutable—they cannot be changed after they are
created.


#Examples:

name = "john"
print(name.upper()) # Output: JOHN

# lower():
title = "The Great Gatsby"
print(title.lower()) # Output: the great gatsby

# title():
full_name = "muhammad abdullah"
print(full_name.title()) # Output: Muhammad Abdullah

# Chaining methods:
message = "hello world"
print(message.title().upper()) # Output: HELLO WORLD

# Storing the new string:
name = "alice"
new_name = name.upper()
print(new_name) # Output: ALICE

'''

#7. Using Variables in Strings
'''
Definition: You can embed the values of variables directly into strings. The best way to do
this is using f-strings (formatted string literals).

Logic: F-strings are prefixed with the letter f (or F). Any variable name placed inside 
curly braces {} within the string will be replaced by its value when the string is created.


#Examples:

#Simple f-string:
name = "Eric"
print(f"Hello, {name}!")

#Using multiple variables:
first = "John"
last = "Doe"
print(f"Full name: {first} {last}")

#Using a method in an f-string:
name = "eric"
print(f"Hello, {name.title()}!")

#Assigning the f-string to a variable:
city = "Paris"
travel_message = f"I love traveling to {city}."
print(travel_message)

#Using an expression in an f-string:
x = 10
y = 5
print(f"The sum is {x + y}.")

'''

#8. Adding Whitespace to Strings with Tabs or Newlines
'''
Definition: Whitespace characters are non-printing characters that create space. The most
common ones are the newline (\n) for a new line and the tab (\t) for a tab space. These are
called escape sequences.

Logic: Python recognizes these special character combinations and inserts the corresponding 
whitespace. This allows you to format output neatly for readability.


#Examples:

#Newline \n:
print("Languages:\nPython\nC++\nJavaScript")

#Tab \t:
print("\tHello world")

#Combining \n and \t:
print("List:\n\tItem 1\n\tItem 2")

#\n in a variable:
address = "123 Main St\nAnytown, USA"
print(address)

#Using f-string with \t:
name = "Bob"
print(f"Name:\t{name}")

'''

#9. Stripping Whitespace
'''
Definition: String methods can be used to permanently remove whitespace from the beginning,
 end, or both sides of a string.

Logic: These methods are .lstrip() (left strip), .rstrip() (right strip), and .strip().
They return a new string with the whitespace removed, leaving the original string untouched.



#Examples:

#lstrip() (removes leading whitespace):
name = "  Python"
print(name.lstrip()) # Output: Python

#rstrip() (removes trailing whitespace):
name = "Python   "
print(name.rstrip()) # Output: Python

#strip() (removes both):
name = "   Python   "
print(name.strip()) # Output: Python

#Removing a specific character:
text = "---Hello---"
print(text.strip('-')) # Output: Hello

#Using it for user input:
username = input("Enter your username: ").strip()

'''
#10. Removing Prefixes

'''
Definition: Python's .removeprefix() method removes a specified prefix from the beginning of 
a string if it exists.

Logic: This method is useful for cleaning up filenames or other strings with a known starting
sequence that you want to get rid of. It returns a new string without the prefix.

#Examples:

#Simple prefix removal:
filename = "file_report.txt"
print(filename.removeprefix("file_")) # Output: report.txt

#Removing from a URL:
url = "https://www.google.com"
print(url.removeprefix("https://")) # Output: www.google.com

#Case-sensitive:
text = "My_Text"
print(text.removeprefix("my_")) # Output: My_Text

#Using a variable for the prefix:
prefix = "data_"
file = "data_2023.csv"
print(file.removeprefix(prefix)) # Output: 2023.csv

#Without a prefix:
text = "simple_word"
print(text.removeprefix("prefix_")) # Output: simple_word
'''

#11. Avoiding Syntax Errors with Strings
'''
Definition: A SyntaxError occurs when you write code that doesn't follow Python's rules 
for grammar. A common mistake with strings is using a quote type inside a string that matches
its outside quotes.

Logic: Python's interpreter needs to know where a string starts and ends. If you use a
single quote inside a single-quoted string, the interpreter will think the string has
ended prematurely. You must use different quote types or escape the inner quote.


#Examples:

#SyntaxError:
print('He said, 'Hello'!')

#Correct (different quotes):
print("He said, 'Hello'!")

#Correct (escaping):
print('He said, \'Hello\'!')

#SyntaxError (missing closing quote):
message = "This is a message

#Correct:
message = "This is a message"

'''

#12. Numbers

'''
Definition: Numbers are a data type used to store numerical values. Python supports two main
types of numbers: integers (whole numbers) and floats (numbers with a decimal point).

Logic: Python understands how to perform mathematical operations on numbers. It recognizes
them as numerical values, not just characters.

#Examples:

#Integer:
age = 25

#Float:
price = 19.99

#Mathematical operations:
sum = 5 + 3
product = 2.5 * 4
division = 10 / 3

#Negative numbers:
temperature = -5

#Large numbers (with underscores):
population = 1_000_000
'''

#13. Integers

'''
Definition: Integers are whole numbers without a fractional part (e.g., 5, -10, 100).

Logic: Integers are precise and used for counting or discrete values. Python performs all
standard arithmetic operations on them.

#Examples:

#Addition:
result = 10 + 5

#Subtraction:
result = 20 - 7

#Multiplication:
result = 4 * 6

#Division (floor division):
result = 10 // 3 # Output: 3

#Exponentiation:
result = 2 ** 3 # Output: 8
'''

#14. Floats

'''
Definition: Floats are numbers with a decimal point. They are used to represent non-whole
numbers or measurements.

Logic: Floats are used when precision is needed for fractional parts. Operations involving a
float will usually result in a float, even if the result is a whole number.

#Examples:

#Division with float result:
result = 10 / 2 # Output: 5.0

#Mix of integer and float:
result = 10 + 2.5 # Output: 12.5

#Complex float operations:
result = 3.14 * 2.5 + 1.0

#Floating point precision:
0.1 + 0.2 # Output: 0.30000000000000004

#Using floats for percentages:
discount = 0.25
total = 50 * discount
'''

#15. Integers and Floats
'''
Definition: You can perform operations with both integers and floats. When you do, Python
automatically converts the integer to a float to ensure the result is a float.

Logic: This is an implicit type conversion. Python follows a rule where an operation 
involving a float always produces a float result to maintain precision.

#Examples:

print(5 + 2.5) # Output: 7.5

print(10 * 3.0) # Output: 30.0

print(8.0 / 4) # Output: 2.0

print(2 ** 3.0) # Output: 8.0

print(50 - 15.5) # Output: 34.5'''

#16. Underscores in Numbers
'''
Definition: You can use underscores (_) to make large numbers more readable. They are 
ignored by the Python interpreter and do not affect the value of the number.

Logic: This is a purely cosmetic feature for human readability. It allows you to group 
digits just like you would with commas in a standard number format, but without causing a
syntax error.

#Examples:

#Integer:
population = 7_000_000

#Float:
price = 1_234_567.89

#Long series of digits:
card_number = 1234_5678_9012_3456

#In a calculation:
total_score = 100_000 + 50_000

#or a binary number (no, this is not a pythonic way to write binary, it is just an example):
big_number = 1000_1000_1000
'''

#17. Multiple Assignment

'''
Definition: You can assign values to multiple variables in a single line.

Logic: This is a convenient shorthand. The values on the right side of the = are assigned
to the variables on the left in the same order. The number of variables must match the number
of values.


#Examples:

#Assigning three variables:
x, y, z = 10, 20, 30

#Assigning different data types:
name, age, is_active = "Alice", 25, True

#Swapping values:
a, b = 1, 2
a, b = b, a # a is now 2, b is now 1

#Assigning the same value to multiple variables:
x = y = z = 0

#Unpacking a list:
colors = ["red", "green", "blue"]
c1, c2, c3 = colors

'''

#18. Constants

'''
Definition: A constant is a variable whose value is not meant to change throughout the life
of the program. While Python doesn't have a strict "constant" type, the convention is to use
all uppercase letters for the variable name.

Logic: By using a constant, you signal to other programmers that this value should not be 
modified. It helps to prevent accidental changes to important data.


#Examples:

#PI:
PI = 3.14159

#Gravity:
GRAVITY = 9.8

#Max Users:
MAX_USERS = 1000

#Default Theme:
DEFAULT_THEME = "dark"

#Conversion rate:
USD_TO_EUR = 0.92

'''

#19. Comments
'''
Definition: Comments are lines in your code that are ignored by the Python interpreter. 
They are used to explain what the code does, why it does it, and how it works.

Logic: Comments are for human readability. They are essential for making your code 
maintainable for yourself and for anyone else who needs to read it later.

#Examples:

#Single-line comment:
# This line calculates the total sales.
total_sales = 5000

#In-line comment:
age = 30  # User's age in years

#Multi-line comment (using triple quotes):
""" This function retrieves user data from the database. It returns a dictionary of user information. """

#Explaining a complex line:
result = (x ** 2) + 5 * y # Calculate a quadratic expression

#Commenting out code (for debugging):
# print("Debug message: user logged in.")
'''

#20. The Zen of Python

#Definition: The Zen of Python is a collection of guiding principles for writing good Python
#code. It is accessed by typing import this in the Python interpreter.

#Logic: These principles are not rules but a philosophy for making code beautiful, readable,
#and efficient. They encourage clarity and discourage complexity.

#Examples:
'''
"Beautiful is better than ugly."

Python

# Ugly
a=5;b=10;c=15
# Beautiful
a = 5
b = 10
c = 15
"Explicit is better than implicit."

Python

# Implicit (not clear what we're doing)
for i in range(len(my_list)):
    my_list[i] *= 2
# Explicit (clear what we're doing)
doubled_list = [x * 2 for x in my_list]
"Readability counts."

Python

# Unreadable
def s(a,b):return a+b
# Readable
def add_numbers(num1, num2):
    return num1 + num2
"Simple is better than complex."

Python

# Complex
if x == True and y == False:
    #...
# Simple
if x and not y:
    #...
"Errors should never pass silently."

Python

# Bad practice (errors are ignored)
try:
    divide_by_zero = 10 / 0
except:
    pass
# Good practice (errors are handled gracefully)
try:
    divide_by_zero = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
    
    '''