'''
#Changing Case in a String with Methods

name = "Muhammad Abdulllah"
print(name.title())
print(name.upper())
print(name.lower())
'''

'''

#Using Variables in Strings
first_name = "Muhammad"
Last_name = "Abdullah"

full_name = f"{first_name} {Last_name}"
print(full_name)
print(f"Hello, {full_name.title()}!")
print("Hello, " + full_name.title() + "!")
print("Hey There! This is my new program\t" + full_name.title() + "!")

#Adding Whitespace to Strings with Tabs or Newlines
print("Languages:\nPython\nC++\nJavaScript")


First_name = "Prompt"
Second_name = "Engineering"

full_name = f"{first_name}\n{Second_name}"
print(full_name)

print("Languages:\n\tPython\n\tC++\n\tJavaScript")

'''
'''
#You can also use f-strings to compose a message, and then assign the
#entire message to a variable:
first_name = "Muhammad"
last_name = "Abdullah"
full_name = f"{first_name} {last_name}"
message = f"Hello, {full_name.title() + " enjoy"}!"
print(message)
'''
#This code displays the message Hello, Ada Lovelace! as well, but by
#assigning the message to a variable 1 we make the final print() call much
#simpler 2


#Adding Whitespace to Strings with Tabs or Newlines
'''
print("python")

print("Languages:\nPython\nC\nJavaScript")
'''

#You can also combine tabs and newlines in a single string. The string
#"\n\t" tells Python to move to a new line, and start the next line with a tab.
#The following example shows how you can use a one-line string to generate
#four lines of output:


#print("Languages:\n\tPython\n\tC++\n\tJavaScript")

#Newlines and tabs will be very useful in the next two chapters, when
#you start to produce many lines of output from just a few lines of code.

'''
#Stripping Whitespace

favorite_language = "python"

# Example of rstrip()
favorite_language = favorite_language.rstrip()
print(favorite_language)  # Output: 'python'

# Example of lstrip()
favorite_language = "   JavaScript"
favorite_language = favorite_language.lstrip()
print(favorite_language)  # Output: 'JavaScript'

# Example of strip()
favorite_language = "   pandas   "
favorite_language = favorite_language.strip()
print(favorite_language)  # Output: 'pandas'

'''
#To remove the whitespace from the string, you strip the whitespace
#from the right side of the string and then associate this new value with
#the original variable 1. Changing a variable’s value is done often in programming. This is how a variable’s value can be updated as a program is
#executed or in response to user input.
#You can also strip whitespace from the left side of a string using the
#lstrip() method, or from both sides at once using strip():

'''

favorite_language = ' python '
print(favorite_language.rstrip())  # Output: ' python'
print(favorite_language.lstrip())  # Output: 'python '
print(favorite_language.strip())   # Output: 'python'
'''

#In this example, we start with a value that has whitespace at the beginning and the end 1. We then remove the extra space from the right side 2,
#from the left side 3, and from both sides 4. Experimenting with these stripping functions can help you become familiar with manipulating strings. In
#the real world, these stripping functions are used most often to clean up
#user input before it’s stored in a program.

#You can also use these methods inside a print() call to display a
#string without whitespace, but leave the value associated with the
#variable unchanged. For example, the following code would display the
#value of favorite_language without any whitespace, but the value of
#favorite_language would still have the whitespace when printed again:

#Removing Prefixes

#When working with strings, another common task is to remove a prefix.
#Consider a URL with the common prefix https://. We want to remove this
#prefix, so we can focus on just the part of the URL that users need to enter
#into an address bar. Here’s how to do that:

'''

nostarch_url = 'https://nostarch.com'
url_without_prefix = nostarch_url.removeprefix('https://')
print(url_without_prefix)
'''

#Avoiding Syntax Errors with Strings
'''
message = "One of Python's strengths is its diverse community."
print(message)
'''

#However, if you use single quotes, Python can’t identify where the string
#should end:
'''
message = "One of Python's strengths is its diverse community."
print(message)
'''


#Personal Message
'''
name = "Muhammad"
message = f"Hello {name}, would you like to learn some Python today?"
print(message)
'''

'''
name = "Abdullah"
message = f"Hello, {name.title()}, would you like to learn Python after Pandas?"
print(message)
print(message.lower())
'''

'''

degree = "BBIT (Bachelor of Business Information Technology)"
print(degree)
print(degree.lower())
print(degree.upper() + '\n')
print(degree.title() + '\n')
print(degree.strip() + '\n')
print(degree.rstrip() + '\n')
print(degree.lstrip() + '\n')
print(degree.removeprefix("BBIT") + '\n')
print(degree.removeprefix("Bachelor") + '\n')
print(degree.removeprefix("Business") + '\n')
print(degree.removeprefix("Information") + '\n')
print(degree.removeprefix("Technology") + '\n')
'''

#Famous Quote

#This exercise focuses on printing a formatted string that includes a quote and its author,
#demonstrating the use of quotation marks within a string.

'''
famous_person = "Albert Einstein"
message = f'{famous_person} once said, “A person who never made a mistake never tried anything new.”'

print(message)
'''
'''
#Stripping Names

name = "  \tMuhammad\n\t"

print("Original name:")
print(name)

print("\nUsing lstrip():")
print(name.lstrip())

print("\nUsing rstrip():")
print(name.rstrip())

print("\nUsing strip():")
print(name.strip())
'''

'''
#File Extensions

filename = 'python_notes.txt'
clean_filename = filename.removesuffix('txt')
print(clean_filename)


filename = "the python_crash course book by eric mathess" 
clean_filename = filename.removesuffix('by eric mathesss')
clean_filename = filename.removeprefix('the')

print(clean_filename)
'''

'''

#Integers
#You can add (+), subtract (-), multiply (*), and divide (/) integers in Python.

 
#Integers
#You can add (+), subtract (-), multiply (*), and divide (/) integers in Python.
print( 2 + 3)
#5#
print( 3 - 2)
#1
print( 2 * 3)
#6
print( 3 / 2)
#1.5
#In a terminal session, Python simply returns the result of the operation.
#Python uses two multiplication symbols to represent exponents:
print( 3 **2)
#9
print( 3 **3)
#27
print( 10 **6)
#1000000
#Python supports the order of operations too, so you can use multiple
#operations in one expression. You can also use parentheses to modify the
#order of operations so Python can evaluate your expression in the order
#you specify. For example:
print( 2 + 3*4)
#14
print( 2 +3 * 4)
#20
#The spacing in these examples has no effect on how Python evaluates
#the expressions; it simply helps you more quickly spot the operations that
#have priority when you’re reading through the code.

'''

'''
#Floats
#Python calls any number with a decimal point a float.

print( 0.1 + 0.1)
print(0.2+2.3/6.2*5.2)
print (0.2 + 0.2)
print(0.4+6.1-5.4/5.21*5420.21)
print( 2 * 0.1*69.3+65.21*65.0-54.21/56.248)
print(0.2/56.0/56.0+954.32*65.41/56.21)
print( 2 * 0.2)

print(654.32/65.21*6.25-654.21*6.32+54)


print(0.2 + 0.1)
print( 3 * 0.1)


#This happens in all languages and is of little concern. Python tries to
#find a way to represent the result as precisely as possible, which is sometimes
#difficult given how computers have to represent numbers internally. Just
#ignore the extra decimal places for now; you’ll learn ways to deal with the
#extra places when you need to in the projects in Part II.

'''

'''
#Integers and Floats
#When you divide any two numbers, even if they are integers that result in a
#whole number, you’ll always get a float:


print( 4/2)
print(2.0)
#If you mix an integer and a float in any other operation, you’ll get a
#float as well:
print( 1 + 2.0)
print(3.0)
print(2 * 3.0)
print(6.0/6.3)
print( 3.0 ** 2)
print(9.0)

#Python defaults to a float in any operation that uses a float, even if the
#output is a whole number.


'''

'''
#Underscores in Numbers
#When you’re writing long numbers, you can group digits using underscores
#to make large numbers more readable:
universe_age = 14_000_000_000

print(universe_age)


#When you print a number that was defined using underscores, Python
#prints only the digits:

#Python ignores the underscores when storing these kinds of values.
#Even if you don’t group the digits in threes, the value will still be unaffected. 
# To Python, 1000 is the same as 1_000, which is the same as 10_00. This
#feature works for both integers and floats. 

#Multiple Assignment
x, y, z = 0, 0, 0
a, b ,c = 1, 2, 3

t,y,u = 4 +5 ,7-7,9*9

#You need to separate the variable names with commas, and do the same
#with the values, and Python will assign each value to its respective variable.
#As long as the number of values matches the number of variables, Python
#will match them up correctly.


# Constants

MAX_CONNECTIONS = 5000

#When you want to treat a variable as a constant in your code, write the
#name of the variable in all capital letters.

'''
 
'''
#                          TRY IT YOURSELF
#2-9. Number Eight: Write addition, subtraction, multiplication, and division
#operations that each result in the number 8. Be sure to enclose your operations
#in print() calls to see the results. You should create four lines that look like this:
print(5+3) # Answer
#Your output should be four lines, with the number 8 appearing once on
#each line.

#2-10. Favorite Number: Use a variable to represent your favorite number. Then,
#using that variable, create a message that reveals your favorite number. Print
#that message.

favourite_number = 7
message = f"My favourite number is {favourite_number}."
print(message)

'''

'''
message_1 = 'Beautiful is better than ugly.'

message_2 = "Explicit is better than implicit."

message_3 = "Simple is better than complex."

message_4 = "Complex is better than complicated."

message_5 = "Flat is better than nested."

message_6 = "Sparse is better than dense."

message_7 = "Readability counts."

message_9 = "Special cases aren't special enough to break the rules."

message_10 = "Although practicality beats purity."

message_11 = "Errors should never pass silently."

message_13 = "Unless explicitly silenced."

message_14 = "In the face of ambiguity, refuse the temptation to guess."

message_15 = "There should be one—and preferably only one—obvious way to do it."

message_16 = "Although that way may not be obvious at first unless you're Dutch."

message_17 = "Now is better than never."

message_18 = "Although never is often better than right now."

message_19 = "If the implementation is hard to explain, it's a bad idea."

message_20 = "If the implementation is easy to explain, it msage_1a good idea."

mesagge_21 = "Namespaces are one honking great idea—let's do more of those!"

'''


'''
# Store messages in a dictionary with a unique key for each
zen_of_python = {
	"1": "Beautiful is better than ugly.",
	"2": "Explicit is better than implicit.",
	"3": "Simple is better than complex.",
	"4": "Complex is better than complicated.",
	"5": "Flat is better than nested.",
	"6": "Sparse is better than dense.",
	"7": "Readability counts.",
	"9": "Special cases aren't special enough to break the rules.",
	"10": "Although practicality beats purity.",
	"11": "Errors should never pass silently.",
	"13": "Unless explicitly silenced.",
	"14": "In the face of ambiguity, refuse the temptation to guess.",
	"15": "There should be one—and preferably only one—obvious way to do it.",
	"16": "Although that way may not be obvious at first unless you're Dutch.",
	"17": "Now is better than never.",
	"18": "Although never is often better than right now.",
	"19": "If the implementation is hard to explain, it's a bad idea.",
	"20": "If the implementation is easy to explain, it may be a good idea.",
	"21": "Namespaces are one honking great idea—let's do more of those!"
}

#loop throuuh the dictionary and print messages with conditions

for key, message in zen_of_python.items():
	# Print messages with an odd key in uppercase and with a bullet point
	if int(key) % 2 != 0:
		print(f".{message.upper()}")
	# Print messages with an even key in normal case and with a bullet point
	else:
		print(f".{message}")
  
  '''
  
  