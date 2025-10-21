

#Reading the Contents of a File
'''
from pathlib import Path

path = Path('pi_digits.txt')
contents = path.read_text()
print(contents)
'''
'''
# Import the Path class from the pathlib module — used for handling file paths easily
from pathlib import Path

# Create a Path object that points to the file 'pi_digits.txt'
# (Make sure this file exists in the same directory as your Python script)
path = Path('pi_digits.txt')

# Read the entire contents of the file using read_text()
# This returns the file contents as a single string
contents = path.read_text()

# Use strip() to remove any extra blank lines or spaces from the beginning and end
contents = contents.strip()

# Print the contents of the file to the console
print(contents)
'''
#To work with the contents of a file, we need to tell Python the path to
#the file. A path is the exact location of a file or folder on a system. Python
#provides a module called pathlib that makes it easier to work with files and
#directories, no matter which operating system you or your program’s users
#are working with. A module that provides specific functionality like this is
#often called a library, hence the name pathlib.

#Note
#VS Code looks for files in the folder that was most recently opened. If you’re using VS
#Code, start by opening the folder where you’re storing this chapter’s programs. For
#example, if you’re saving your program files in a folder called chapter_10, press
#CTRL-O (⌘-O on macOS), and open that folder.


#Accessing a File’s Lines

'''
from pathlib import Path
path = Path('pi_digits.txt')
contents = path.read_text()
lines = contents.splitlines()
for line in lines:
 print(line)
 
 
'''
'''
# Import the Path class from the pathlib module — makes working with file paths easier
from pathlib import Path

# Create a Path object pointing to the file named 'pi_million_digits.txt'
# (Make sure this file exists in the same directory as your Python script)
path = Path('pi_million_digits.txt')

# Read the entire text content of the file into a single string variable
contents = path.read_text()

# Split the contents into a list of lines (each line is one string in the list)
lines = contents.splitlines()

# Create an empty string to hold all digits of pi without line breaks
pi_string = ''

# Loop through each line in the list 'lines'
for line in lines:
    # Remove any leading whitespace using lstrip() and add it to pi_string
    pi_string += line.lstrip()

# Print only the first 52 characters of the pi string followed by "..." to show a preview
print(f"{pi_string[:52]}...")

# Print the total number of digits (characters) stored in pi_string
print(len(pi_string))

 '''
 
'''
pi_string += line.strip()
birthday = input("Enter your birthday, in the form mmddyy: ")
if birthday in pi_string:
 print("Your birthday appears in the first million digits of pi!")
else:
 print("Your birthday does not appear in the first million digits of pi.")
'''

#Writing to a File

#One of the simplest ways to save data is to write it to a file. When you write
#text to a file, the output will still be available after you close the terminal
#containing your program’s output. You can examine output after a program
#finishes running, and you can share the output files with others as well. You
#can also write programs that read the text back into memory and work with
#it again later.

#Writing a Single Line

#Once you have a path defined, you can write to a file using the write_text()
#method. To see how this works, let’s write a simple message and store it in a
#file instead of printing it to the screen:

'''
from pathlib import Path
path = Path('programming.txt')
path.write_text("I love programming.")
'''

#The write_text() method takes a single argument: the string that you
#want to write to the file. This program has no terminal output, but if you
#open the file programming.txt, you’ll see one line:
#programming.txt I love programming.

#Note
#Python can only write strings to a text file. If you want to store numerical data
#in a text file, you’ll have to convert the data to string format first using the str() function.

#Writing Multiple Lines

#from pathlib import Path
#contents = "I love programming.\n"
#contents += "I love creating new games.\n"
#contents += "I also love working with data.\n"
#path = Path('programming.txt')
#path.write_text(contents)


#Storing Data

#Many of your programs will ask users to input certain kinds of information.
#You might allow users to store preferences in a game or provide data for a visualization. Whatever the
# focus of your program is, you’ll store the information
#users provide in data structures such as lists and dictionaries. When users close
#a program, you’ll almost always want to save the information they entered. A
#simple way to do this involves storing your data using the json module.
##The json module allows you to convert simple Python data structures
#into JSON-formatted strings, and then load the data from that file the next
#time the program runs. You can also use json to share data between different Python programs. 
# Even better, the JSON data format is not specific to
#Python, so you can share data you store in the JSON format with people
#who work in many other programming languages. It’s a useful and portable
#format, and it’s easy to learn.

#Note
#The JSON (JavaScript Object Notation) format was originally developed for
#JavaScript. However, it has since become a common format used by many languages,
#including Python.

#Using json.dumps() and json.loads()

'''
from pathlib import path
import json
numbers = [2, 3, 5, 7, 11, 13]
path = Path('numbers.json')
contents = json.dumps(numbers)
path.write_text(contents)


from pathlib import Path
import json
path = Path('numbers.json')
contents = path.read_text()
numbers = json.loads(contents)
print(numbers)'''

#We make sure to read from the same file we wrote to 1. Since the data
#file is just a text file with specific formatting, we can read it with the read_text()
#method 2. We then pass the contents of the file to json.loads() 3. This function takes in a JSON-formatted string and returns a Python object (in this
#case, a list), which we assign to numbers. Finally, we print the recovered list of
#numbers and see that it’s the same list created in number_writer.py:
#[2, 3, 5, 7, 11, 13]

#Saving and Reading User-Generated Data

from pathlib import Path
import json
path = Path('username.json')
if path.exists():
 contents = path.read_text()
 username = json.loads(contents)
 print(f"Welcome back, {username}!")
else:
 username = input("What is your name? ")
 contents = json.dumps(username)
 path.write_text(contents)
 print(f"We'll remember you when you come back, {username}!")
