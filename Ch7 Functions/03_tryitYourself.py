
#-------------------------------------------TRY IT YOURSELF---------------------------------------------


#-----------------------------------------7-1.--------------------------------------------------
# Message: Write a function called display_message() that prints one sentence telling everyone what you are learning about in this chapter. Call the
#function, and make sure the message displays correctly.

'''
def display_message():
    """Display a message about what I'm learning."""
    print("I'm learning about functions in this chapter.")
display_message()

'''

#-----------------------------------------7-2.---------------------------------------------------
# Favorite Book: Write a function called favorite_book() that accepts one
#parameter, title. The function should print a message, such as One of my
#favorite books is Alice in Wonderland. Call the function, making sure to
#include a book title as an argument in the function call.

'''

def favourite_book(title):
    """Display a message about my favorite book."""
    print(f"One of my favorite books is {title.title()}.")
    favourite_book("Alice in Wonderland")
'''

#------------------------------------------7-3.-------------------------------------------------- 
# T-Shirt: Write a function called make_shirt() that accepts a size and the
#text of a message that should be printed on the shirt. The function should print a
#sentence summarizing the size of the shirt and the message printed on it.
#Call the function once using positional arguments to make a shirt. Call the
#function a second time using keyword arguments.

# A function that describes a shirt's size and the message printed on it.

'''
# --- Step 1: Define the function with two parameters: size and message ---
def make_shirt(size, message):
    """Summarize the shirt's size and the message to be printed on it."""
    # Print the description of the shirt
    print(f"\nThe shirt size is {size.upper()} and it will say: \"{message}\"")

# --- Step 2: Call the function using positional arguments ---
# The order matters: first argument goes to size, second goes to message
make_shirt("medium", "Code is life!")

# --- Step 3: Call the function using keyword arguments ---
# The order does NOT matter here because we specify which parameter gets which value
make_shirt(message="Python is awesome!", size="large")

'''

#-----------------------------------------7-4.---------------------------------------------------
# Large Shirts: Modify the make_shirt() function so that shirts are large
#by default with a message that reads I love Python. Make a large shirt and a
#medium shirt with the default message, and a shirt of any size with a different
#message.

# A function that makes shirts with default size and message.

# --- Step 1: Define the function with default values ---
'''
def make_shirt(size="large", message="I love Python"):
    """Summarize the shirt's size and the message to be printed on it."""
    # Print the shirt description
    print(f"\nThe shirt size is {size.upper()} and it will say: \"{message}\"")

# --- Step 2: Make a large shirt with the default message ---
make_shirt()

# --- Step 3: Make a medium shirt with the default message ---
make_shirt(size="medium")

# --- Step 4: Make a shirt of any size with a custom message ---
make_shirt(size="small", message="Keep coding, keep growing!")
'''


#-----------------------------------------7-5.---------------------------------------------------
# Cities: Write a function called describe_city() that accepts the name of
#a city and its country. The function should print a simple sentence, such as
#Reykjavik is in Iceland. Give the parameter for the country a default value.
#Call your function for three different cities, at least one of which is not in the
#default country.

# A function that describes a city and its country, with a default country value.
'''
# --- Step 1: Define the function with a default parameter for country ---
def describe_city(city, country="Iceland"):
    """Print a sentence stating which country a city is in."""
    # Print the message with the city and country
    print(f"{city.title()} is in {country.title()}.")

# --- Step 2: Call the function with default country ---
describe_city("reykjavik")   # Uses default country "Iceland"

# --- Step 3: Call the function with another city (still default country) ---
describe_city("akureyri")    # Also in default "Iceland"

# --- Step 4: Call the function with a city in a different country ---
describe_city("paris", "france")  # Overrides default with "France"
'''


#===============================================7-6.================================================
# City Names: Write a function called city_country() that takes in the name
#of a city and its country. The function should return a string formatted like this:
#"Santiago, Chile"
#Call your function with at least three city-country pairs, and print the values
#that are returned.
#(continued)
#142   Chapter 8

# A function that returns a neatly formatted city, country string.

# --- Step 1: Define the function ---

'''
def city_country(city, country):
    """Return a string formatted like 'City, Country'."""
    formatted_name = f"{city.title()}, {country.title()}"
    return formatted_name


# --- Step 2: Call the function with 3 city-country pairs and print results ---

# Call with Santiago, Chile
print(city_country("santiago", "chile"))

# Call with Paris, France
print(city_country("paris", "france"))

# Call with Tokyo, Japan
print(city_country("tokyo", "japan"))

'''

#=================================================7-7.===============================================
# Album: Write a function called make_album() that builds a dictionary
#describing a music album. The function should take in an artist name and an
#album title, and it should return a dictionary containing these two pieces of
#information. Use the function to make three dictionaries representing different
#albums. Print each return value to show that the dictionaries are storing the
#album information correctly.
#Use None to add an optional parameter to make_album() that allows you to
#store the number of songs on an album. If the calling line includes a value for
#the number of songs, add that value to the album’s dictionary. Make at least
#one new function call that includes the number of songs on an album.

# A function that builds a dictionary describing a music album.


# 8-7. Album
# A function that builds a dictionary describing a music album.

# --- Step 1: Define the function with an optional parameter ---
def make_album(artist_name, album_title, num_songs=None):
    """Return a dictionary with information about an album."""
    
    # Create a dictionary with artist and title
    album = {
        "artist": artist_name.title(),   # store artist name with proper capitalization
        "title": album_title.title()     # store album title with proper capitalization
    }
    
    # If the optional parameter num_songs has a value, add it to the dictionary
    if num_songs:
        album["songs"] = num_songs
    
    # Return the finished album dictionary
    return album


# --- Step 2: Call the function without number of songs (basic version) ---

# Album 1
album1 = make_album("metallica", "master of puppets")
print(album1)   # shows dictionary info for the album

# Album 2
album2 = make_album("pink floyd", "the dark side of the moon")
print(album2)

# Album 3
album3 = make_album("nirvana", "nevermind")
print(album3)


# --- Step 3: Call the function with number of songs (extended version) ---

# Album 4 with songs
album4 = make_album("linkin park", "hybrid theory", 12)
print(album4)

# Album 5 with songs
album5 = make_album("coldplay", "parachutes", 10)
print(album5)

# Album 6 with songs
album6 = make_album("queen", "a night at the opera", 14)
print(album6)


#=================================================7-8.===============================================
# User Albums: Start with your program from Exercise 7-7. Write a while
#loop that allows users to enter an album’s artist and title. Once you have that
#information, call make_album() with the user’s input and print the dictionary
#that’s created. Be sure to include a quit value in the while loop
'''
 # 8-8. User Albums
# This program lets a user enter album information repeatedly
# and creates dictionaries describing each album using make_album().

# --- Step 1: Define the make_album() function from Exercise 8-7 ---
def make_album(artist_name, album_title, num_songs=None):
    """Return a dictionary describing a music album."""
    
    # Create a dictionary with artist and title
    album = {
        "artist": artist_name.title(),   # capitalize artist name
        "title": album_title.title()     # capitalize album title
    }
    
    # If the optional num_songs value is provided, include it
    if num_songs:
        album["songs"] = num_songs
    
    # Return the completed album dictionary
    return album


# --- Step 2: Start a while loop to collect user input ---
while True:
    print("\nEnter album information (or type 'quit' to stop):")
    
    # Ask for artist name
    artist = input("Artist name: ")
    if artist.lower() == 'quit':   # if user types 'quit', stop the loop
        break
    
    # Ask for album title
    title = input("Album title: ")
    if title.lower() == 'quit':    # if user types 'quit', stop the loop
        break
    
    # Optional: ask for number of songs (user may leave blank)
    songs = input("Number of songs (press Enter to skip): ")
    if songs.lower() == 'quit':    # if user types 'quit', stop the loop
        break
    
    # If songs is not blank, convert it to an integer, otherwise keep it None
    if songs.strip():
        songs = int(songs)
    else:
        songs = None
    
    # --- Step 3: Call the function with user input ---
    album_info = make_album(artist, title, songs)
    
    # --- Step 4: Print the album dictionary ---
    print("\nCreated Album Dictionary:")
    print(album_info)

'''
#------------------------------------------------==7-9------------------------------------------------
# Messages: Make a list containing a series of short text messages. Pass the
#list to a function called show_messages(), which prints each text message.

'''
# A program that prints each text message from a list.

# --- Step 1: Define a function that accepts a list of messages ---
def show_messages(messages):
    """Print all messages in the list one by one."""
    
    # Loop through the list of messages
    for message in messages:
        # Print each message on its own line
        print(message)


# --- Step 2: Create a list of short text messages ---
text_messages = [
    "Hey, how are you?",
    "Don’t forget our meeting at 5pm.",
    "Happy Birthday! 🎉",
    "Call me when you’re free."
]

# --- Step 3: Pass the list to the function ---
show_messages(text_messages)
'''

#-------------------------------------------------7-10.=========================----------------------
# Sending Messages: Start with a copy of your program from Exercise 8-9.
#Write a function called send_messages() that prints each text message and
#moves each message to a new list called sent_messages as it’s printed. After
#calling the function, print both of your lists to make sure the messages were
#moved correctly.

# A program that prints each text message and moves it to another list.

'''
# --- Step 1: Define the send_messages() function ---
def send_messages(messages, sent_messages):
    """Print each message and move it to sent_messages list."""
    
    # While there are still messages left in the original list
    while messages:
        # Remove the last message from messages (pop)
        current_message = messages.pop()
        
        # Print the message to simulate "sending"
        print(f"Sending message: {current_message}")
        
        # Append the message to the sent_messages list
        sent_messages.append(current_message)


# --- Step 2: Create a list of short text messages ---
text_messages = [
    "Hey, how are you?",
    "Don’t forget our meeting at 5pm.",
    "Happy Birthday! 🎉",
    "Call me when you’re free."
]

# --- Step 3: Create an empty list for sent messages ---
sent_messages = []

# --- Step 4: Call the function to move messages ---
send_messages(text_messages, sent_messages)

# --- Step 5: Print both lists to check results ---
print("\nFinal lists:")
print("Original text_messages list:", text_messages)   # should now be empty
print("Sent messages list:", sent_messages)           # should contain all messages

 '''

#-------------------------------------------------7-11.-------------------------------------------------
# Archived Messages: Start with your work from Exercise 7-10. Call the function send_messages()
# with a copy of the list of messages. After calling the function, print both of your lists to show that 
# the original list has retained its messages.

# Modify the program from 8-10 to keep the original list intact.

# --- Step 1: Define the send_messages() function ---

def send_messages(messages, sent_messages):
    """Print each message and move it to sent_messages list."""
    # While there are still messages left in the copy
    while messages:
        # Remove the last message from the list (pop)
     current_message = messages.pop()
     # Print the message to simulate sending
    print(f"Sending message: {current_message}")
        
    # Add the message to sent_messages list
    sent_messages.append(current_message)

# --- Step 2: Create the original list of messages ---

text_messages = [
    "Hey, how are you?",
    "Don’t forget our meeting at 5pm.",
    "Happy Birthday! 🎉",
    "Call me when you’re free."
]
# --- Step 3: Create an empty list for sent messages ---
sent_messages = []
# --- Step 4: Call send_messages with a COPY of text_messages ---
# The [:] makes a full copy of the list so the original isn't changed
send_messages(text_messages[:], sent_messages)

# --- Step 5: Print both lists to check results ---
print("\nFinal lists after calling with a copy:")
print("Original text_messages list:", text_messages)   # should still have all messages
print("Sent messages list:", sent_messages)           # should contain all messages


#-------------------------------------------------7-12.-------------------------------------------------
# Sandwiches: Write a function that accepts a list of items a person wants
#on a sandwich. The function should have one parameter that collects as many
#items as the function call provides, and it should print a summary of the sandwich that’s being ordered.
# Call the function three times, using a different number of arguments each time.
#8-13. User Profile: Start with a copy of user_profile.py from page 148. Build a
#profile of yourself by calling build_profile(), using your first and last names
#and three other key-value pairs that describe you.

# A function that accepts a list of items for a sandwich using *args.

# 8-12. Sandwiches
# A function that accepts a list of items for a sandwich using *args.
'''
# --- Step 1: Define the function ---
def make_sandwich(*items):  
    """
    Print a summary of the sandwich being ordered.
    *items allows any number of toppings to be passed.
    """
    
    # Print a header for the sandwich order
    print("\nMaking a sandwich with the following items:")
    
    # Loop through each item in the arguments
    for item in items:
        # Print each item in the sandwich
        print(f"- {item}")


# --- Step 2: Call the function with different numbers of arguments ---

# First sandwich order with 2 items
make_sandwich("ham", "cheese")

# Second sandwich order with 3 items
make_sandwich("turkey", "lettuce", "tomato")

# Third sandwich order with 4 items
make_sandwich("chicken", "mayo", "pickles", "onions")


    '''
#=============================-------------------7-14.--------------------------------------------------- 
# Cars: Write a function that stores information about a car in a dictionary. The function should always 
# receive a manufacturer and a model name. It
#should then accept an arbitrary number of keyword arguments. Call the function with the required 
# information and two other name-value pairs, such as a
#color or an optional feature. Your function should work for a call like this one:
#car = make_car('subaru', 'outback', color='blue', tow_package=True)
#Print the dictionary that’s returned to make sure all the information was stored correctly

# A program that builds a user profile using keyword arguments (**kwargs).

'''
# --- Step 1: Define the function ---

def build_profile(first, last, **user_info):
    
     """
    Build a dictionary containing everything we know about a user.
    - first: first name
    - last: last name
    - **user_info: any number of additional keyword arguments
    """
    
      # Start with a dictionary containing the first and last names
      
     profile = {}
     profile['first_name'] = first
     profile['last_name'] = last
     
      # Add the rest of the key-value pairs passed in **user_info
      
     for key, value in user_info.items():
          profile[key] = value
          
    # Return the complete profile dictionary
     return profile
 
 # --- Step 2: Build your profile ---
# Call the function with your first and last names, and extra info

# Call the function with your first and last names, and extra info
my_profile = build_profile(
    'John',           # First name
    'Walker',            # Last name
    age=21,           # Extra key-value pair
    hobby='Coding',   # Another key-value pair
    language='Python' # Another key-value pair
)

# --- Step 3: Print the profile to confirm it worked ---
print(my_profile)
      
      
'''

#-----------------------------------------------7-15.------------------------------------------------
#Printing Models: Put the functions for the example printing_models.py in a
#separate file called printing_functions.py. Write an import statement at the top
#of printing_models.py, and modify the file to use the imported functions.

# printing_functions.py
# --- A separate module file containing reusable functions ---
'''


def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design until none are left.
    - unprinted_designs: list of designs that still need to be printed
    - completed_models: list of designs that have already been printed
    """
    while unprinted_designs:   # Continue until the list is empty
        current_design = unprinted_designs.pop()   # Take the last design
        print(f"Printing model: {current_design}")  # Simulate printing
        completed_models.append(current_design)    # Move it to completed list


def show_completed_models(completed_models):
    """
    Show all the models that have been printed.
    """
    print("\nThe following models have been printed:")
    for model in completed_models:   # Loop through the list
        print(model)                 # Print each model

'''

#-----------------------------------------------7-16.------------------------------------------------
#Imports: Using a program you wrote that has one function in it, store that
#function in a separate file. Import the function into your main program file, and
#call the function using each of these approaches:
#import module_name
#from module_name import function_name
#from module_name import function_name as fn
#import module_name as mn
#from module_name import *


# greet_functions.py
# --- A separate module file containing one function ---
'''
def greet_user(name):
    """Print a simple greeting."""
    print(f"Hello, {name.title()}! Welcome to Python imports.")

# main.py
# --- Main program demonstrating different import styles ---

# 1. Import the entire module
import greet_functions
greet_functions.greet_user("Alice")   # Call with module name


# 2. Import just the function directly
from greet_functions import greet_user
greet_user("Bob")   # Call directly, no module name needed


# 3. Import the function with an alias
from greet_functions import greet_user as gu
gu("Charlie")   # Call using alias


# 4. Import the module with an alias
import greet_functions as gf
gf.greet_user("Diana")   # Call function through module alias


# 5. Import everything from the module
from greet_functions import *
greet_user("Eve")   # Call directly, works same as (2)

'''

#---------------------------------------------7-17.---------------------------------------------------
#Styling Functions: Choose any three programs you wrote for this chapter,
#and make sure they follow the styling guidelines described in this section.


# example_albums.py
# A small CLI program to build album dictionaries and show them, styled to PEP8.

#Example 1
'''
from typing import Dict, Optional, List  # import type hints we will use

def make_album(artist: str, title: str, num_songs: Optional[int] = None) -> Dict[str, object]:
    """Build and return a dictionary describing an album.
    
    Args:
        artist: The artist name.
        title: The album title.
        num_songs: Optional number of songs on the album.
    
    Returns:
        A dict with artist (capitalized), title (capitalized), and optional songs.
    """
    album: Dict[str, object] = {}  # create the album dictionary
    album["artist"] = artist.title()  # store artist with title-case
    album["title"] = title.title()  # store title with title-case
    if num_songs is not None:  # only include songs key when provided
        album["songs"] = num_songs  # add songs count
    return album  # return the assembled dictionary


def prompt_for_album() -> Optional[Dict[str, object]]:
    """Prompt the user for album info and return album dict or None to quit."""
    artist = input("Artist name (or 'quit' to stop): ").strip()  # get artist input
    if artist.lower() == "quit":  # allow quitting
        return None  # signal caller to stop
    title = input("Album title (or 'quit' to stop): ").strip()  # get title input
    if title.lower() == "quit":  # allow quitting after title
        return None  # signal caller to stop
    songs_raw = input("Number of songs (optional, press Enter to skip): ").strip()  # optional songs
    if songs_raw == "":  # if empty string
        return make_album(artist, title)  # return album without songs
    try:
        songs = int(songs_raw)  # try converting to int
    except ValueError:
        print("Invalid number for songs — skipping songs field.")  # notify user of invalid number
        return make_album(artist, title)  # return album without songs on error
    return make_album(artist, title, songs)  # return album including songs


def display_albums(albums: List[Dict[str, object]]) -> None:
    """Pretty-print a list of album dictionaries."""
    if not albums:  # if list is empty
        print("No albums to display.")  # inform user
        return  # nothing more to do
    print("\nCollected albums:")  # header
    for idx, album in enumerate(albums, start=1):  # iterate with index
        artist = album.get("artist", "Unknown")  # safe get artist
        title = album.get("title", "Unknown")  # safe get title
        songs = album.get("songs")  # maybe None
        if songs is not None:  # if songs present
            print(f"{idx}. {artist} — {title} ({songs} songs)")  # print with songs
        else:
            print(f"{idx}. {artist} — {title}")  # print without songs


def main() -> None:
    """Main function to collect albums until user quits."""
    albums: List[Dict[str, object]] = []  # list to store created albums
    while True:  # keep prompting until user asks to quit
        album = prompt_for_album()  # get album or None
        if album is None:  # if user decided to quit
            break  # exit loop
        albums.append(album)  # store returned album
        print("Album added!")  # confirm to user
    display_albums(albums)  # show all collected albums


if __name__ == "__main__":  # run main only when executed as script
    main()  # call main
'''
#Example 2
'''
# example_messages.py
# Shows how to send messages, preserve original list by working on a copy, and keep order.

from typing import List  # import typing for clarity


def show_messages(messages: List[str]) -> None:
    """Print all messages in the provided list without modifying it."""
    for message in messages:  # iterate in original order
        print(message)  # print each message


def send_messages(messages: List[str], sent: List[str]) -> None:
    """Send messages by moving them from messages to sent, preserving order.
    
    This function removes messages from the front of the 'messages' list
    so the sending order matches the original list order.
    """
    while messages:  # continue until messages list is empty
        current = messages.pop(0)  # pop from front to preserve order
        print(f"Sending message: {current}")  # simulate sending
        sent.append(current)  # append to sent list


def main() -> None:
    """Prepare lists and call send_messages using a copy to preserve original messages."""
    original_messages: List[str] = [  # initial messages
        "Hey, are we still on for tonight?",
        "Meeting postponed to 4pm.",
        "Happy anniversary!",
        "Please review the attached file."
    ]
    sent_messages: List[str] = []  # empty list to collect sent messages
    # Call send_messages with a COPY of original_messages to preserve it
    send_messages(original_messages[:], sent_messages)  # use slice copy
    print("\nOriginal messages (unchanged):")  # header for clarity
    show_messages(original_messages)  # show original (should still have all items)
    print("\nSent messages:")  # header
    show_messages(sent_messages)  # show messages that were "sent"


if __name__ == "__main__":  # only run when script executed directly
    main()  # call main

'''

'''
#Example 3

# example_cars.py
# Demonstrates make_car with dataclass, kwargs, and serializing to JSON.

from dataclasses import dataclass, asdict  # dataclass for structured data
from typing import Any, Dict  # typing helpers
import json  # for serialization


@dataclass  # automatically create init/repr/eq
class Car:
    """Data class representing a car with flexible extra attributes."""
    manufacturer: str  # car manufacturer
    model: str  # car model
    extras: Dict[str, Any]  # dictionary for optional features


def make_car(manufacturer: str, model: str, **extras: Any) -> Car:
    """Create and return a Car dataclass instance.
    
    Args:
        manufacturer: Manufacturer name.
        model: Model name.
        **extras: Arbitrary keyword attributes (color='blue', tow_package=True, etc.)
    
    Returns:
        Car dataclass instance that holds manufacturer, model, and extras dict.
    """
    car = Car(manufacturer=manufacturer.title(), model=model.title(), extras=extras)  # create Car
    return car  # return created dataclass object


def car_to_json(car: Car) -> str:
    """Serialize a Car instance to a compact JSON string for storage or transmission."""
    return json.dumps(asdict(car), ensure_ascii=False)  # convert dataclass to dict then JSON


def main() -> None:
    """Create several cars and display them and their JSON representation."""
    car1 = make_car("subaru", "outback", color="blue", tow_package=True)  # car with extras
    car2 = make_car("tesla", "model s", color="red", autopilot=True, range_km=600)  # EV example
    car3 = make_car("toyota", "corolla", color="white", hybrid=False, warranty_years=3)  # standard car
    print(car1)  # show dataclass repr of car1
    print(car2)  # show dataclass repr of car2
    print(car3)  # show dataclass repr of car3
    print("\nJSON representations:")
    print(car_to_json(car1))  # JSON output for car1
    print(car_to_json(car2))  # JSON for car2
    print(car_to_json(car3))  # JSON for car3


if __name__ == "__main__":  # guard so main runs only as script
    main()  # call main
'''