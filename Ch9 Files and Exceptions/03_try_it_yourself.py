

#TRY IT YOURSELF
#----------------------------------------------10-1.---------------------------------------------------
# Learning Python: Open a blank file in your text editor and write a few lines
#summarizing what you’ve learned about Python so far. Start each line with the
#phrase In Python you can. . . . Save the file as learning_python.txt in the same
#directory as your exercises from this chapter. Write a program that reads the file
#and prints what you wrote two times: print the contents once by reading in the
#entire file, and once by storing the lines in a list and then looping over each line.
#(continued)
#-------------------------------------------------------------------------------------------------------
'''
# Import Path from the pathlib module to handle file paths easily
from pathlib import Path

# Create a Path object that points to the text file
path = Path('learning_python.txt')

# Check if the file exists before trying to read it
if path.exists():
    # --- Method 1: Read the entire file at once ---
    contents = path.read_text(encoding='utf-8')

    print("=== Reading the entire file at once ===")
    print(contents)

    # --- Method 2: Read the file line by line ---
    lines = contents.splitlines()

    print("\n=== Reading the file line by line ===")
    for line in lines:
        print(line)

else:
    print(f" File found: {path.resolve()}")
    print("💡 Tip: Make sure 'learning_python.txt' exists in the same folder as this script.")

'''


#------------------------------------------------ 10-2.------------------------------------------------
# Learning C: You can use the replace() method to replace any word in a
#string with a different word. Here’s a quick example showing how to replace
#'dog' with 'cat' in a sentence:
##>>> message = "I really like dogs."
#>>> message.replace('dog', 'cat')
#'I really like cats.'
#Read in each line from the file you just created, learning_python.txt, and
#replace the word Python with the name of another language, such as C. Print
#each modified line to the screen.
#-------------------------------------------------------------------------------------------------------

import os

# Define the file name that the script will work with
file_path = 'learning_python.txt'

# --- HELPER FUNCTION: Ensure the input file exists ---
def create_input_file(path):
    """Creates the necessary input file with sample content."""
    # Sample content related to Python
    sample_content = (
        "Python is a general-purpose, high-level programming language.\n"
        "I enjoy working with Python for data analysis.\n"
        "The simplicity and readability of Python are unmatched."
    )
    print(f"Creating sample file: {path}...")
    try:
        # Open the file in write mode ('w'), which creates it if it doesn't exist
        with open(path, 'w') as file:
            file.write(sample_content)
        print("File created successfully.\n")
    except Exception as e:
        print(f"An error occurred while creating the file: {e}")

# --- MAIN SOLUTION FUNCTION ---
def replace_language_name(path, original='Python', replacement='C'):
    """
    Reads a file, replaces an original word with a replacement word on each line,
    and prints the modified lines.
    """
    print(f"--- Modifying content for file: {path} ---")

    try:
        # 1. Open the file in read mode ('r'). 'with' ensures automatic closing.
        with open(path, 'r') as file:
            # 2. Read all lines from the file into a list.
            lines = file.readlines()

    except FileNotFoundError:
        # This handles the exact error you received.
        print(f"\nERROR: File not found at '{path}'. Please ensure it exists.")
        return # Stop execution if the file isn't there

    # 3. Iterate and process each line.
    for line in lines:
        # .rstrip(): Removes trailing whitespace (including the newline character \n).
        # .replace(): Substitutes all instances of the original word with the replacement.
        modified_line = line.rstrip().replace(original, replacement)

        # 4. Print the modified line.
        print(modified_line)

    print("\n--- Processing complete ---")


# --- Execution ---

# 1. Ensure the file exists before attempting to read it
#    (This step prevents the FileNotFoundError)
if not os.path.exists(file_path):
    create_input_file(file_path)

# 2. Run the main function
replace_language_name(file_path, original='Python', replacement='C')



#-------------------------------------------------10-3.-------------------------------------------------
# Simpler Code: The program file_reader.py in this section uses a temporary
#variable, lines, to show how splitlines() works. You can skip the temporary
##variable and loop directly over the list that splitlines() returns:
#for line in contents.splitlines():
#Remove the temporary variable from each of the programs in this section,
#to make them more concise.
#-------------------------------------------------------------------------------------------------------
'''
# 1. Variable Assignment
# Define the name of the file to be opened.
file_path = 'learning_python.txt'

# 2. Error Handling Block
# Start a 'try' block to anticipate and handle the FileNotFoundError.
try:
    # 3. File Context Manager
    # Open the file in read mode ('r'). The 'with' statement acts as a context manager,
    # ensuring the file is automatically closed, even if errors occur.
    with open(file_path, 'r') as file:

        # 4. Direct Looping (The concise part of the solution)
        # The 'for' loop iterates directly over the list of lines returned by file.readlines().
        # This eliminates the need for a separate 'lines = file.readlines()' variable.
        for line in file.readlines():

            # 5. Line Processing and Output
            # Process the line by removing any trailing whitespace (like the newline character '\n')
            # using .rstrip() and then print the clean line to the console.
            print(line.rstrip())

# 6. Exception Handling
# If the file specified in file_path does not exist when open() is called,
# this 'except' block catches the error and prints a friendly message instead of crashing the program.
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found. Please ensure it is in the correct directory.")

'''
#-------------------------------------------------10-4.-------------------------------------------------
# Guest: Write a program that prompts the user for their name. When they
#respond, write their name to a file called guest.txt.
#-------------------------------------------------------------------------------------------------------

'''
# The input() function displays the string prompt and waits for the user to type
# a response, storing that response in the 'name' variable.
name = input("Please enter your name: ")

# 2. Define the target file path.
# This variable holds the name of the file where the data will be saved.
file_path = 'guest.txt'

# 3. Open the file for writing.
# The 'with open(...)' statement opens the file.
# The mode 'w' means "write mode." If guest.txt exists, its contents will be
# erased (overwritten); if it doesn't exist, it will be created.
# We use 'with' to ensure the file is closed automatically.
with open(file_path, 'w') as file:
    # 4. Write the name to the file.
    # The .write() method takes the string stored in the 'name' variable and
    # writes it to the file object 'file'.
    file.write(name)

# 5. Confirmation message.
# This print statement provides feedback to the user, confirming the action was successful.
print(f"Thank you! Your name has been written to {file_path}.")

# The 'with' block has ended, and the file is now safely closed.


'''

#-------------------------------------------------10-5.-------------------------------------------------
# Guest Book: Write a while loop that prompts users for their name. Collect
#all the names that are entered, and then write these names to a file called
#guest_book.txt. Make sure each entry appears on a new line in the file.
#-------------------------------------------------------------------------------------------------------

'''
# 1. Define the target file path.
# This is the file where all the guest names will be stored.
file_path = 'guest_book.txt'

# 2. Start the main loop control variable.
# This boolean variable controls when the while loop should stop executing.
running = True

# 3. Inform the user about the program.
print("Welcome to the Guest Book entry system!")
print("(Enter 'quit' at any time to finish.)")

# 4. Start the 'with' block for file handling.
# We open the file in 'append' mode ('a'). This ensures that new entries are
# added to the end of the file, keeping all previous entries intact.
# The file remains open throughout the loop for continuous writing.
with open(file_path, 'a') as file:

    # 5. Start the main input loop.
    while running:
        # 6. Prompt the user for their name.
        # The input() function captures the user's response.
        name = input("Please enter your name: ")

        # 7. Check for the exit condition.
        # If the user enters 'quit' (case-insensitive), the loop stops.
        if name.lower() == 'quit':
            # 8. Update the loop control variable to False.
            running = False
            # 9. Print a friendly exit message.
            print("\nThank you for signing the guest book! All names have been saved.")

        # 10. Handle the valid entry case.
        # If the input is not 'quit', it must be a name to be saved.
        else:
            # 11. Write the name to the file.
            # We must explicitly add the newline character ('\n') after the name
            # to ensure the next entry starts on a new line in the file.
            file.write(f"{name}\n")
            # 12. Provide immediate feedback to the user.
            print(f"Hello, {name}! Your name has been recorded.")

# 13. End of the 'with' block.
# The file is automatically closed here, ensuring all data is saved correctly.


'''
#--------------------------------------------------10-6.------------------------------------------------
# Addition: One common problem when prompting for numerical input
#occurs when people provide text instead of numbers. When you try to convert
#the input to an int, you’ll get a ValueError. Write a program that prompts for
#two numbers. Add them together and print the result. Catch the ValueError if
#either input value is not a number, and print a friendly error message. Test your
#program by entering two numbers and then by entering some text instead of a
#number.
#-------------------------------------------------------------------------------------------------------
'''
# 1. Start a main loop for continuous testing.
# This loop allows the user to test the program multiple times without restarting.
while True:
    # 2. Prompt for the first number.
    # The input() function captures the user's response as a string.
    first_number_str = input("\nPlease enter the first number (or 'q' to quit): ")

    # 3. Check for the exit condition.
    # If the user enters 'q' (or 'Q'), we break out of the while loop.
    if first_number_str.lower() == 'q':
        break

    # 4. Prompt for the second number.
    # The input() function captures the user's response as a string.
    second_number_str = input("Please enter the second number: ")

    # 5. Start the error handling block.
    # The 'try' block contains the code that might cause an exception (the ValueError).
    try:
        # 6. Convert input to integers.
        # This is where the ValueError occurs if the input strings are not valid numbers.
        num1 = int(first_number_str)
        num2 = int(second_number_str)

        # 7. Perform the addition (only runs if both conversions succeed).
        result = num1 + num2

        # 8. Print the successful result.
        print(f"The sum of {num1} and {num2} is: {result}")

    # 9. Handle the expected exception.
    # If the code inside 'try' fails due to the conversion to int, the program jumps here.
    except ValueError:
        # 10. Print a friendly error message.
        # This message tells the user exactly what went wrong in a non-technical way.
        print("\n[Error] Oops! One of your inputs was not a valid number. Please try again with digits only.")

# 11. Exit message after the loop breaks.
print("\nProgram finished. Goodbye!")

'''


#------------------------------------------------10-7.-------------------------------------------------
# Addition Calculator: Wrap your code from Exercise 10-5 in a while loop
#so the user can continue entering numbers, even if they make a mistake and
#enter text instead of a number.
#-------------------------------------------------------------------------------------------------------

'''

# 1. Start a main loop for continuous testing.
# The 'while True' loop runs indefinitely until a 'break' condition is met.
while True:
    # 2. Prompt for the first number.
    # The input() function captures the user's response as a string.
    first_number_str = input("\nPlease enter the first number (or 'q' to quit): ")

    # 3. Check for the exit condition.
    # If the user enters 'q' (or 'Q'), we break out of the while loop, ending the program.
    if first_number_str.lower() == 'q':
        break

    # 4. Prompt for the second number.
    # The input() function captures the second user response.
    second_number_str = input("Please enter the second number: ")

    # 5. Start the error handling block.
    # The 'try' block contains the code that is expected to run, but might cause an exception.
    try:
        # 6. Convert input to integers.
        # This is the line that will raise a ValueError if either string cannot be converted (e.g., if text is entered).
        num1 = int(first_number_str)
        num2 = int(second_number_str)

        # 7. Perform the addition (this only runs if both int() conversions succeed).
        result = num1 + num2

        # 8. Print the successful result.
        print(f"The sum of {num1} and {num2} is: {result}")

    # 9. Handle the expected exception.
    # If a ValueError occurs in the 'try' block, the program jumps here,
    # skipping the addition and print statements above.
    except ValueError:
        # 10. Print a friendly error message.
        # The program then loops back to the beginning to ask for new input.
        print("\n[Error] Oops! One of your inputs was not a valid number. Please try again with digits only.")

# 11. Exit message after the loop breaks.
print("\nProgram finished. Goodbye!")

'''

#-------------------------------------------------10-8.-------------------------------------------------
# Cats and Dogs: Make two files, cats.txt and dogs.txt. Store at least three
#names of cats in the first file and three names of dogs in the second file. Write
#a program that tries to read these files and print the contents of the file to the
#screen. Wrap your code in a try-except block to catch the FileNotFound error,
#and print a friendly message if a file is missing. Move one of the files to a different location on your system, and make sure the code in the except block
#executes properly.
#--------------------------------------------------------------------------------------------------------

# Import the os module so we can use file-system utilities if needed later
import os

# Define a helper function that writes example files so you can test immediately
def create_sample_files():
    # Open (or create) a file named 'cats.txt' in write mode
    with open('cats.txt', 'w', encoding='utf-8') as cat_file:
        # Write three cat names to the file, each on its own line
        cat_file.write("Whiskers\n")
        cat_file.write("Mittens\n")
        cat_file.write("Shadow\n")
    # Open (or create) a file named 'dogs.txt' in write mode
    with open('dogs.txt', 'w', encoding='utf-8') as dog_file:
        # Write three dog names to the file, each on its own line
        dog_file.write("Buddy\n")
        dog_file.write("Rex\n")
        dog_file.write("Daisy\n")

# Define a helper function that tries to read a file and prints its contents
def read_and_print_file(filename):
    # Try block to catch a FileNotFoundError if the file is missing
    try:
        # Open the requested file for reading with UTF-8 encoding
        with open(filename, 'r', encoding='utf-8') as f:
            # Read all lines from the file and store them in a list
            lines = f.readlines()
    # Handle the specific exception when the file cannot be found
    except FileNotFoundError:
        # Print a friendly message that includes the filename so the user knows which file is missing
        print(f"  Could not find the file: {filename}")
        # Exit the function early since there's nothing to print for this file
        return
    # If no exception occurred, print a header showing which file is being displayed
    print(f"\nContents of {filename}:")
    # Loop through each line we read from the file
    for line in lines:
        # Use rstrip() to remove trailing newline characters when printing
        print("  " + line.rstrip())

# Main program execution starts here
if __name__ == "__main__":
    # Create sample files so the script can be run immediately for testing
    create_sample_files()
    # Inform the user that sample files were created
    print("Sample files 'cats.txt' and 'dogs.txt' created (or overwritten) for testing.")
    # Attempt to read and print the cats.txt file (with error handling inside the helper)
    read_and_print_file('cats.txt')
    # Attempt to read and print the dogs.txt file (with error handling inside the helper)
    read_and_print_file('dogs.txt')
    # PRINT INSTRUCTIONS: explain how to test the except block by moving one file
    print("\nTo test the FileNotFound handling, move or rename one of the files (for example 'dogs.txt')")
    print("and run this script again — you should see the friendly missing-file message for that file.")




#-------------------------------------------------10-9.-------------------------------------------------
# Silent Cats and Dogs: Modify your except block in Exercise 10-7 to fail
#silently if either file is missing.
#--------------------------------------------------------------------------------------------------------
'''
# Import the os module for potential filesystem operations (not strictly needed here)
import os

# Function to create sample cats.txt and dogs.txt files for testing.
def create_sample_files():
    # Open 'cats.txt' for writing (this will create or overwrite the file).
    with open('cats.txt', 'w', encoding='utf-8') as cat_file:
        # Write three cat names, each followed by a newline so they appear on separate lines.
        cat_file.write("Whiskers\n")
        cat_file.write("Mittens\n")
        cat_file.write("Shadow\n")
    # Open 'dogs.txt' for writing (this will create or overwrite the file).
    with open('dogs.txt', 'w', encoding='utf-8') as dog_file:
        # Write three dog names, each on its own line.
        dog_file.write("Buddy\n")
        dog_file.write("Rex\n")
        dog_file.write("Daisy\n")

# Function that tries to read a file and prints its contents.
# If the file is missing, it fails silently (does nothing) per Exercise 10-9.
def read_and_print_file_silent(filename):
    # Try to open and read the file.
    try:
        # Open the requested file for reading with UTF-8 encoding.
        with open(filename, 'r', encoding='utf-8') as f:
            # Read all lines from the file.
            lines = f.readlines()
    # Catch the case where the file does not exist.
    except FileNotFoundError:
        # Fail silently: do not print a message, do not raise an error.
        # 'pass' is a no-op statement that lets the program continue.
        pass
        # Return early so we don't try to print `lines` which wouldn't be defined.
        return
    # If we reached this point, the file existed and lines were read.
    # Print a header to indicate which file's contents follow.
    print(f"\nContents of {filename}:")
    # Loop through each line and print it without adding extra blank lines.
    for line in lines:
        # rstrip() removes the trailing newline so print adds a single newline.
        print("  " + line.rstrip())

# Main execution block. This code runs when the script is executed directly.
if __name__ == "__main__":
    # Create sample files for testing convenience.
    # If you do not want files to be created automatically, you can comment out this line.
    create_sample_files()

    # Inform the user that sample files were created.
    # This message is optional; remove it if you want the script to be completely silent when files are missing.
    print("Sample files 'cats.txt' and 'dogs.txt' created (or overwritten) for testing.")

    # Try to read and print cats.txt. If it's missing, the function will fail silently.
    read_and_print_file_silent('cats.txt')

    # Try to read and print dogs.txt. If it's missing, the function will fail silently.
    read_and_print_file_silent('dogs.txt')

    # Final note to the user explaining how to test silent failure.
    # This note is informational and can be removed if you want absolutely no output.
    print("\nTo test silent failure: move or rename one of the files (for example 'dogs.txt') and run the script again.")
    print("You should see only the contents of the file that remains; no error or warning will be printed for missing files.")

    '''
    
#------------------------------------------------10-10.-------------------------------------------------
# Common Words: Visit Project Gutenberg (https://gutenberg.org) and find
#a few texts you’d like to analyze. Download the text files for these works, or
#copy the raw text from your browser into a text file on your computer.
#You can use the count() method to find out how many times a word or
#phrase appears in a string. For example, the following code counts the number
#of times 'row' appears in a string:
#>>> line = "Row, row, row your boat"
#>>> line.count('row')
#2
#>>> line.lower().count('row')
#3
#Notice that converting the string to lowercase using lower() catches all
#appearances of the word you’re looking for, regardless of how it’s formatted.
#Write a program that reads the files you found at Project Gutenberg and
#determines how many times the word 'the' appears in each text. This will be
#an approximation because it will also count words such as 'then' and 'there'.
#Try counting 'the ', with a space in the string, and see how much lower your
#count is.
#--------------------------------------------------------------------------------------------------------

'''
# Import the os module to list files in the current directory if needed.
import os
# Import the regular expressions module to count words using word boundaries.
import re

# List file names you want to analyze.
# If you leave this list empty (files_to_check = []), the script will analyze all .txt files in the current directory.
files_to_check = []

# If the user didn't supply any specific files, build a list of all .txt files in the current directory.
if not files_to_check:
    # os.listdir() returns a list of filenames in the current working directory.
    all_files = os.listdir('.')
    # Use a list comprehension to filter for filenames that end with '.txt' (case-insensitive).
    files_to_check = [fn for fn in all_files if fn.lower().endswith('.txt')]

# If no .txt files were found, inform the user and stop the script.
if not files_to_check:
    # Print a friendly message — no files to analyze.
    print("No .txt files found in the current directory and no filenames specified in files_to_check.")
else:
    # Loop through each file in our list to analyze them one by one.
    for filename in files_to_check:
        # Print a header so the results for each file are easy to read.
        print(f"\nAnalyzing file: {filename}")
        try:
            # Try to open the file in read mode using UTF-8 encoding (handles most Gutenberg files).
            with open(filename, 'r', encoding='utf-8') as f:
                # Read the entire file into a single string variable.
                text = f.read()
        # If the file can't be opened (missing or permission problem), catch the error.
        except (FileNotFoundError, PermissionError) as e:
            # Print a friendly message and continue to the next file.
            print(f"  ⚠️  Could not open {filename}: {e}")
            # Skip to the next file in the loop.
            continue

        # Convert the whole text to lowercase so counting is case-insensitive.
        text_lower = text.lower()

        # Method 1: naive substring count for 'the' (counts 'then', 'there', etc.)
        count_substring = text_lower.count('the')

        # Method 2: substring count for 'the ' (the word followed by a space) as a slightly better approximation.
        count_substring_space = text_lower.count('the ')

        # Method 3 (recommended): use regex with word boundaries to count 'the' as a standalone word.
        # \b matches word boundaries; r'\bthe\b' matches only whole-word 'the'.
        # re.findall returns a list of matches; len(...) is the number of matches.
        count_word_boundary = len(re.findall(r'\bthe\b', text_lower))

        # Print the three counts so you can compare how they differ.
        print(f"  count('the') .................. (naive substring) : {count_substring}")
        print(f"  count('the ') ................. (trailing space)   : {count_substring_space}")
        print(f"  re.findall(r'\\bthe\\b') ...... (word-boundary)    : {count_word_boundary}")

        # Optional: show a short sample to illustrate context where 'the' appears (first 3 matches).
        # Use the regex iterator to find match spans and print surrounding text for context.
        matches = list(re.finditer(r'\bthe\b', text_lower))
        # If there are matches, show up to 3 context snippets.
        if matches:
            print("  Example contexts (up to 3):")
            # Limit to first 3 matches to avoid flooding the console for very large texts.
            for m in matches[:3]:
                # Determine start and end indices for a small window around the match for readability.
                start = max(0, m.start() - 20)
                end = min(len(text), m.end() + 20)
                # Print the snippet from the original text (not lowercased) to preserve punctuation/casing.
                snippet = text[start:end].replace('\n', ' ')
                print(f"    ...{snippet}...")
        else:
            # If there are no matches, state that clearly.
            print("  No occurrences of the standalone word 'the' were found (using word-boundary search).")

# End of script.
'''

#-----------------------------------------------10-11.--------------------------------------------------
# Favorite Number: Write a program that prompts for the user’s favorite
#number. Use json.dumps() to store this number in a file. Write a separate program that reads in this value and prints the message “I know your favorite
#number! It’s _____.”
#--------------------------------------------------------------------------------------------------------
'''
# save_favorite_number.py
# Import the json module to convert Python objects to JSON strings
import json

# Prompt the user to enter their favorite number as text
user_input = input("Enter your favorite number: ")

# Try to convert the user input to an integer
# Using a try/except ensures the program doesn't crash if the user types non-numeric text
try:
    # Convert the input string to an integer; use int() so we store a numeric value
    favorite_number = int(user_input)
except ValueError:
    # If conversion fails, inform the user and exit the program gracefully
    print("That doesn't look like a valid integer. Please run the program again and enter a number.")
else:
    # Convert the Python number to a JSON-formatted string using json.dumps()
    # json.dumps(favorite_number) will produce a string like '42'
    json_text = json.dumps(favorite_number)

    # Open (or create) a file named 'favorite_number.json' in write mode
    # Using 'with' ensures the file is closed automatically when we're done writing
    with open('favorite_number.json', 'w', encoding='utf-8') as f:
        # Write the JSON text representation of the number to the file
        f.write(json_text)

    # Inform the user that the number was saved successfully
    print("Your favorite number has been saved to 'favorite_number.json'.")

    
    
    #Second method
    # read_favorite_number.py
# Import json for parsing JSON text and sys to optionally exit the program
import json
import sys

# Attempt to open the file that contains the saved favorite number
try:
    # Open the file in read mode (text mode). 'with' will close the file automatically.
    with open('favorite_number.json', 'r', encoding='utf-8') as f:
        # Read the entire file contents into a string variable
        json_text = f.read()
except FileNotFoundError:
    # If the file does not exist, print a friendly message and exit
    print("I couldn't find 'favorite_number.json'. Make sure you ran the save program first.")
    sys.exit(1)

# Now try to parse the JSON text into a Python object (int)
try:
    # json.loads converts the JSON string back into a Python object (here, a number)
    favorite_number = json.loads(json_text)
except json.JSONDecodeError:
    # If the file content is not valid JSON, inform the user and exit
    print("The file 'favorite_number.json' does not contain valid JSON.")
    sys.exit(1)

# At this point favorite_number should be the number we saved earlier.
# Print the message required by the exercise, substituting the loaded number.
print(f"I know your favorite number! It's {favorite_number}.")

'''
#-----------------------------------------------10-12.--------------------------------------------------
# Favorite Number Remembered: Combine the two programs you wrote in
#Exercise 10-11 into one file. If the number is already stored, report the favorite
#number to the user. If not, prompt for the user’s favorite number and store it in a
#file. Run the program twice to see that it works.
#--------------------------------------------------------------------------------------------------------

# favorite_number_remembered.py
# This program remembers the user's favorite number in a JSON file.
# If a favorite number is already saved, it reports it.
# If not, it asks the user, validates the input, saves it using json.dumps(), and confirms.

'''
import json  # Import the json module for serializing/deserializing JSON

FILENAME = 'favorite_number.json'  # File where the favorite number will be stored

def get_number_from_user():
    
    #Prompt the user repeatedly until they enter a valid integer.
    #Reurn the integer.
    
    while True:
        # Ask the user for their favorite number (input returns a string)
        user_input = input("I don't know your favorite number yet. What is it? ")

        try:
            # Try to convert the input string to an integer
            number = int(user_input)
        except ValueError:
            # If conversion fails, inform the user and loop again to re-prompt
            print("That doesn't look like a valid integer. Please enter a whole number (e.g., 42).")
            continue  # go back to the start of the loop and ask again
        else:
            # If conversion succeeds, return the integer to the caller
            return number

def save_number_to_file(number, filename):
    
   # Convert the Python number to a JSON string using json.dumps()
   # and write it to the specified filename.
    
    # Convert Python object (integer) to JSON string
    json_text = json.dumps(number)

    # Open the file in write mode (this creates or overwrites the file)
    with open(filename, 'w', encoding='utf-8') as f:
        # Write the JSON text to the file
        f.write(json_text)

def load_number_from_file(filename):
    
    #Try to open the given file, read its JSON content, and return the Python value.
    #If the file is not found, raise FileNotFoundError to let the caller handle it.
    #If JSON is invalid, raise json.JSONDecodeError.
    
    # Open the file in read mode and read its content
    with open(filename, 'r', encoding='utf-8') as f:
        json_text = f.read()

    # Convert JSON string back into a Python object (int)
    number = json.loads(json_text)
    return number

def main():
    
    #Main program flow:
    #- Try to load the saved favorite number.
    #- If found, print it.
    #- If not found, prompt user, save the number, and confirm.
    
    try:
        # Attempt to load the favorite number from the JSON file
        favorite_number = load_number_from_file(FILENAME)
    except FileNotFoundError:
        # File doesn't exist, so ask the user for their favorite number
        favorite_number = get_number_from_user()

        # Save the validated number to the JSON file using json.dumps() inside save function
        save_number_to_file(favorite_number, FILENAME)

        # Confirm to the user that we've remembered the number
        print("Thanks! I've remembered your favorite number.")
    except json.JSONDecodeError:
        # The file exists but does not contain valid JSON
        # We treat this as "no valid stored number" and prompt the user to re-enter
        print(f"The file '{FILENAME}' is corrupted or does not contain valid JSON.")
        favorite_number = get_number_from_user()
        save_number_to_file(favorite_number, FILENAME)
        print("Thanks! I've updated and remembered your favorite number.")
    else:
        # If no exceptions occurred, we successfully loaded a number and can report it.
        print(f"I know your favorite number! It's {favorite_number}.")

# Standard Python idiom to run main() when the script is executed directly
if __name__ == "__main__":
    main()


'''


#------------------------------------------------10-13.--------------------------------------------------
# User Dictionary: The remember_me.py example only stores one piece of
#information, the username. Expand this example by asking for two more pieces
#of information about the user, then store all the information you collect in a
#dictionary. Write this dictionary to a file using json.dumps(), and read it back
#in using json.loads(). Print a summary showing exactly what your program
#remembers about the user.
#--------------------------------------------------------------------------------------------------------

# user_dictionary.py
# This program stores and remembers multiple pieces of user information
# using a dictionary saved to a JSON file with json.dumps() and read back with json.loads().
'''
import json  # import the json module to serialize/deserialize JSON strings

FILENAME = 'user_data.json'  # name of the file where user info will be stored

def prompt_for_username():
    # Prompt user for a username and return the stripped string
    username = input("Enter your username: ").strip()
    # If the user just presses Enter, allow empty string but you could re-prompt if desired
    return username

def prompt_for_age():
    # Continuously prompt until the user provides a valid integer for age
    while True:
        age_input = input("Enter your age (whole number): ").strip()
        try:
            # Try converting the input to an integer
            age = int(age_input)
        except ValueError:
            # If conversion fails, inform the user and loop again to re-prompt
            print("That doesn't look like a valid whole number. Please enter an integer for your age.")
            continue
        else:
            # If conversion succeeds, return the integer age
            return age

def prompt_for_favorite_language():
    # Prompt user for their favorite programming language (or any favorite language)
    fav_lang = input("Enter your favorite programming language: ").strip()
    # Return the provided string (could be empty if user pressed Enter)
    return fav_lang

def collect_user_info():
    # Collect all required fields from the user and return them as a dictionary
    # Prompt for username
    username = prompt_for_username()
    # Prompt for age and validate
    age = prompt_for_age()
    # Prompt for favorite language
    favorite_language = prompt_for_favorite_language()
    # Build and return the dictionary with the collected information
    return {"username": username, "age": age, "favorite_language": favorite_language}

def save_user_info(user_info, filename):
    # Convert the Python dictionary to a JSON-formatted string using json.dumps()
    json_text = json.dumps(user_info)
    # Open the target file in write mode and write the JSON string to it
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(json_text)

def load_user_info(filename):
    # Open the file and read its contents, then convert JSON string back to a Python object
    with open(filename, 'r', encoding='utf-8') as f:
        json_text = f.read()
    # Convert JSON string into a Python dictionary using json.loads()
    data = json.loads(json_text)
    # Return the decoded data
    return data

def print_user_summary(user_info):
    # Print a clear summary of what the program remembers about the user
    print("\nI remember the following about you:")
    # Print username; if missing or empty, show a placeholder
    username = user_info.get("username", "")
    if username:
        print(f"  Username: {username}")
    else:
        print("  Username: (not provided)")
    # Print age; if missing, show a placeholder
    age = user_info.get("age")
    if age is not None:
        print(f"  Age: {age}")
    else:
        print("  Age: (not provided)")
    # Print favorite language; if missing or empty, show a placeholder
    fav_lang = user_info.get("favorite_language", "")
    if fav_lang:
        print(f"  Favorite language: {fav_lang}")
    else:
        print("  Favorite language: (not provided)")
    # Extra blank line for readability
    print()

def main():
    # Main program flow: try to load stored user info; if missing/corrupt, collect and save it.
    try:
        # Try to load user info from the JSON file
        stored_info = load_user_info(FILENAME)
    except FileNotFoundError:
        # If the file doesn't exist, inform the user that we will collect information
        print(f"No saved user data found ({FILENAME}). Let's collect your information.")
        # Collect new user info interactively
        user_info = collect_user_info()
        # Save the collected info to disk using json.dumps() inside save_user_info()
        save_user_info(user_info, FILENAME)
        # Confirm that data was saved
        print(f"Thanks — I've saved your information to '{FILENAME}'.")
        # Print the summary of what we just saved
        print_user_summary(user_info)
    except json.JSONDecodeError:
        # If the file exists but contains invalid JSON, warn and re-collect the data
        print(f"The file '{FILENAME}' exists but is not valid JSON. It will be overwritten.")
        # Re-collect user info to replace corrupted data
        user_info = collect_user_info()
        # Save the new information to the file
        save_user_info(user_info, FILENAME)
        # Confirm and show summary
        print(f"Thanks — I've updated and saved your information to '{FILENAME}'.")
        print_user_summary(user_info)
    else:
        # If loading succeeded, stored_info is a dictionary; show summary of stored info
        print(f"Loaded saved user data from '{FILENAME}'.")
        print_user_summary(stored_info)

# Standard entry point guard so main() runs only when script is executed directly
if __name__ == "__main__":
    main()


'''
#------------------------------------------------10-14.--------------------------------------------------
# Verify User: The final listing for remember_me.py assumes either that the
#user has already entered their username or that the program is running for the
#first time. We should modify it in case the current user is not the person who last
#used the program.
#Before printing a welcome back message in greet_user(), ask the user if
#this is the correct username. If it’s not, call get_new_username() to get the correct
#username.
#--------------------------------------------------------------------------------------------------------

# remember_me_verified.py
# Enhanced remember_me program that verifies the stored username before greeting.
# It uses json.dumps() to save the username and json.loads() to read it.

import json  # Import json to serialize (dumps) and deserialize (loads) the username

FILENAME = 'username.json'  # File where the username will be stored

def get_stored_username(filename):
    """
    Try to read the stored username from the given filename.
    Return the username string if successful.
    If the file is missing or contains invalid JSON, raise the appropriate exception
    so the caller can handle it.
    """
    # Open the file in read mode and read its contents
    with open(filename, 'r', encoding='utf-8') as f:
        json_text = f.read()  # Read the full JSON text from the file
    # Convert the JSON string into a Python object (here, a string)
    username = json.loads(json_text)
    return username  # Return the deserialized username

def get_new_username(filename):
    """
    Prompt the user for a new username, save it to filename using json.dumps(),
    and return the username.
    """
    # Prompt the user for a username and strip leading/trailing whitespace
    username = input("What is your name? ").strip()
    # Convert the Python string to a JSON-formatted string
    json_text = json.dumps(username)
    # Open the file in write mode (create or overwrite) and save the JSON text
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(json_text)
    # Return the username we just saved
    return username

def confirm_username(stored_username):
    """
    Ask the user whether the stored_username is correct.
    Return True if the user confirms, False if not.
    Keep prompting until the user types a valid yes/no response.
    """
    # If there's no stored username to confirm, return False immediately
    if not stored_username:
        return False

    # Ask the user for confirmation in a loop until they give a valid answer
    while True:
        # Show the stored username and ask if it's correct
        answer = input(f"Is your name {stored_username}? (y/n): ").strip().lower()
        # Accept 'y' or 'yes' as confirmation
        if answer in ('y', 'yes'):
            return True
        # Accept 'n' or 'no' as negative confirmation
        if answer in ('n', 'no'):
            return False
        # If input is invalid, inform user and loop again
        print("Please enter 'y' or 'n' (yes or no).")

def greet_user(filename):
    """
    Main function that coordinates reading the stored username (if any),
    verifying it with the current user, and greeting accordingly.
    """
    try:
        # Try to load a stored username from file
        stored_username = get_stored_username(filename)
    except FileNotFoundError:
        # File not found: ask for a new username and save it
        stored_username = get_new_username(filename)
        print(f"We'll remember you when you come back, {stored_username}!")
        return  # Finished after saving and informing user
    except json.JSONDecodeError:
        # File exists but does not contain valid JSON: treat like missing/corrupt file
        print(f"The file '{filename}' is corrupted or not valid JSON.")
        stored_username = get_new_username(filename)
        print(f"We've updated your name and will remember you, {stored_username}!")
        return  # Finished after saving and informing user

    # If we got here, a username was loaded successfully. Confirm with the user.
    if confirm_username(stored_username):
        # User confirmed it's their name — greet them
        print(f"Welcome back, {stored_username}!")
    else:
        # Stored name is not correct for the current user — get and save a new one
        new_username = get_new_username(filename)
        print(f"We'll remember you when you come back, {new_username}!")

# Standard guard to run greet_user when the script is executed directly
if __name__ == "__main__":
    greet_user(FILENAME)




