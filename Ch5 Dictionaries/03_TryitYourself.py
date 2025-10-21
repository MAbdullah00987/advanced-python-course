

#-----------------------------------------------5-1.--------------------------------------------
#Person: Use a dictionary to store information about a person you know.
#Store their first name, last name, age, and the city in which they live. You
#should have keys such as first_name, last_name, age, and city. Print each piece
#of information stored in your dictionary.

'''
Person_I_know = {
    'first_name':'Adin',
    'Last_name':'Ross',
    'age':'25','city':'NY'
    }

print(f"The first and last of the person i know is {Person_I_know['first_name']} {Person_I_know['Last_name']}.")
print(f"The age of person i know is {Person_I_know['age']}")
print(f"The person that i know is lives in {Person_I_know['city']}")

'''

#------------------------------------------5-2.-----------------------------------------------
# Favorite Numbers: Use a dictionary to store people’s favorite numbers.
#Think of five names, and use them as keys in your dictionary. Think of a favorite
#Dictionaries   99
#umber for each person, and store each as a value in your dictionary. Print
#each person’s name and their favorite number. For even more fun, poll a few
#friends and get some actual data for your program.
'''
favourite_numbers = {
    'Tobby' : '14',
    'Abby' : '16',
    'Tommy': '18',
    'Dom': '56'
}

# The problem asks to print each person's name and their favorite number.
# We will use a for loop to easily iterate through all key-value pairs in the dictionary.
# The .items() method returns a list of key-value pairs.
for name,number in favourite_numbers.items():
      # Inside the loop, print the name (key) and the number (value).
      # We use an f-string for clear formatting of the output.
 print(f"{name}'s favourite number is {number}.")
 
 '''
#-------------------------------------5-3.---------------------------------------------------
# Glossary: A Python dictionary can be used to model an actual dictionary.
#However, to avoid confusion, let’s call it a glossary.
# Think of five programming words you’ve learned about in the previous
#chapters. Use these words as the keys in your glossary, and store their
#meanings as values.
#• Print each word and its meaning as neatly formatted output. You might
#print the word followed by a colon and then its meaning, or print the word
#on one line and then print its meaning indented on a second line. Use the
#newline character (\n) to insert a blank line between each word-meaning
#pair in your output

# Create a dictionary named 'glossary' to store programming words (keys) 
# and their meanings (values).
'''
glosarry = {
 'Variable' : 'A name given to a value that can be be stored and change in a program.',
    
 'List' : 'Acollection of items in a particular order. Items in a list that can be modified',
 
 'Dictionary' : 'A collection of key value pairs used to model real world concepts',
 
 'Loop' : 'A way to repeat a block of code muultiple times, such as "for loop" and "white loops"',
 
 'Condtional tests' :
     'An expression that can be evaluated as aither True or False, typically used in if statements'
    
}

# Use a for loop to iterate through each key-value pair in the glossary.
# The .items() method is used to get both the key (word) and the value (definition).

for word,definition in glosarry.items():
     # Print the word (key) on the first line, followed by a colon.
     # The .title() method is used to capitalize the word for neat formatting.
    print(f"{word.title()}:")
      # Print the definition (value) on the second line, using indentation.
    # The newline character (\n) is added at the end to insert a blank line before the next pair.
    print(f"\t{definition.title()}\n")
'''


#-----------------------------------5-4.---------------------------------------------------
# Glossary 2: Now that you know how to loop through a dictionary, clean
#up the code from Exercise 6-3 (page 99) by replacing your series of print()
#calls with a loop that runs through the dictionary’s keys and values. When
#you’re sure that your loop works, add five more Python terms to your glossary.
#When you run your program again, these new words and meanings should
#automatically be included in the output.
#Dictionaries   105
#-------------------------------------=-=-=----------------------=-=-=--------------=-=-=--=

'''

glosarry = {
    # The five terms from Exercise 6-3
 'Variable' : 'A name given to a value that can be be stored and change in a program.',
    
 'List' : 'Acollection of items in a particular order. Items in a list that can be modified',
 
 'Dictionary' : 'A collection of key value pairs used to model real world concepts',
 
 'Loop' : 'A way to repeat a block of code muultiple times, such as "for loop" and "white loops"',
 
 'Condtional tests' :
     'An expression that can be evaluated as aither True or False, typically used in if statements',
    
    # Five NEW Python terms added for Exercise 6-4.
    
    'tuple' : 'An immutable list of items , meaning its values cannot be chnaged after creation',
    
    'function' : 'A named block of code that  performs a specific defined task',
    
    'method' : 'A function that belongs to an action specific task to that that object',
    
    'string' : 'A series of characters usually enclosed in quotes',
    
    'boolen' : 'A value that is either true or false'
}

for word, definition in glosarry.items():
    print(f"{word.title()}:")
    # Print the definition (value) on the second line, indented for neatness.
    # Note: Using .title() on the definition makes all words capitalized, which looks strange.
    # We remove .title() here so only the word is capitalized, leaving the definition readable.
    
    print(f"\t{definition}\n")
'''

#-----------------------------------5-5.----------------------------------------------------
# Rivers: Make a dictionary containing three major rivers and the country
#each river runs through. One key-value pair might be 'nile': 'egypt'.
#• Use a loop to print a sentence about each river, such as The Nile runs
#through Egypt.
#• Use a loop to print the name of each river included in the dictionary.
#• Use a loop to print the name of each country included in the dictionary.
#-------------------------------------------------------------------------------------------
'''
Major_Rivers = {
    'luxemberg' : ['Moselle','Sure(Saure)','OUR'],
    'Singapore' : ['Kallang River','Singapore River','Rochor River'],
    'Ireland' : ['Shannon','River Liffey','River Suir'],
    'Qatar' : ['No Rivers','Wadi','Persian Gulf'],
    'Macao SAR' : ['No Rivers','Pearl River Estuary','Inner Harbour']
}

#Use a loop to print the name of each river included in the dictionary.
for country,rivers in Major_Rivers.items():
    print(f"\n{country.title()}'s major rivers or features:")
    for river in rivers:
        print(f"\t{river}")

'''

#-------------------------------------5-6.--------------------------------------------------
# Polling: Use the code in favorite_languages.py (page 96).
#• Make a list of people who should take the favorite languages poll. Include
##• Loop through the list of people who should take the poll. If they have
#already taken the poll, print a message thanking them for responding.
#If they have not yet taken the poll, print a message inviting them to take
#the poll.
#--------------------------------------------------------------------------------------------

# The original dictionary from favorite_languages.py
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}

# --- Polling Exercise Start ---

# 1. Make a list of people who should take the poll.
# Includes names already in the dictionary (jen, phil) and new names (mike, patricia).
poll_takers = ['jen', 'sarah', 'mike', 'phil', 'patricia', 'edward', 'david']

# 2. Loop through the list of people who should take the poll.
for person in poll_takers:
    # 3. Use an 'if' statement to check if the person's name (key) is in the dictionary.
    if person in favorite_languages:
        # If the name is in the dictionary, they have taken the poll.
        print(f"Thank you, {person.title()}, for responding to the poll!")
    else:
        # If the name is NOT in the dictionary, they need to be invited.
        print(f"{person.title()}, please take a moment to participate in our favorite language poll! ")
    


#--------------------------------------------5-7.-------------------------------------------- 
# People: Start with the program you wrote for Exercise 6-1 (page 98). Make
#two new dictionaries representing different people, and store all three dictionaries in
# a list called people. Loop through your list of people. As you loop through
#the list, print everything you know about each person.
#----------------------------------------------------------------------------------------- ---
'''
# Dictionary 1: Person you know (from Exercise 6-1)
person_one = {
    'first_name': 'ali',
    'last_name': 'khan',
    'age': 35,
    'city': 'lahore',
}

# Dictionary 2: A second person
person_two = {
    'first_name': 'jessica',
    'last_name': 'smith',
    'age': 28,
    'city': 'london',
}

# Dictionary 3: A third person
person_three = {
    'first_name': 'kenji',
    'last_name': 'tanaka',
    'age': 45,
    'city': 'tokyo',
}

# 1. Store all three dictionaries in a list called 'people'.
people = [person_one, person_two, person_three]

# 2. Loop through your list of people.
print("--- Printing Information for All People ---")
for person in people:
    # 3. Print everything you know about each person.
    # We use f-strings and .title() to make the output look clean.

    full_name = f"{person['first_name']} {person['last_name']}"
    
    print(f"\nFull Name: {full_name.title()}")
    print(f"Age: {person['age']}")
    print(f"City: {person['city'].title()}")
    
    # You could also use a nested loop for a more general approach:
    # print(f"\n--- {full_name.title()} ---")
    # for key, value in person.items():
    #     print(f"{key.replace('_', ' ').title()}: {str(value).title()}")

'''


#-------------------------------------------5-8.---------------------------------------------
# Pets: Make several dictionaries, where each dictionary represents a different pet. 
# In each dictionary, include the kind of animal and the owner’s name.
#Store these dictionaries in a list called pets. Next, loop through your list and as
#you do, print everything you know about each pet.
#---------------------------------------------------------------------------------------------

#Dictionary 1: Of Different Pets
pet_one = {
    'kind': 'dog',
    'owner': 'Alice' ,   
    'dog_age':'1 year',
    'kind_1':'German Shephard'
}


#Dictionary 2: Of Different Dogs
pet_two = {
    'kind': 'Cat',
    'owner': 'Seraphina' ,   
    'dog_age':'1.5 year',
    'kind_1':'Persian Cat'
    
}

#Dictionary 3: Of Different Dogs
pet_three = {
    'kind': 'Snake',
    'owner': 'Charlie' ,   
    'dog_age':'2 years',
    'kind_1':'Black Cobra'

}

#Dictionary 4: Of Different Dogs

pet_four = {
    'kind': 'parrot',
    'owner': 'Ohara' ,   
    'dog_age':'2.5 years',
    'kind_1':'Black Palm Cockatoo'
}

#Dictionary 5: Of Different Dogs
pet_five = {
    'kind': 'Parrot Wild',
    'owner': 'Archie ' ,   
    'dog_age':'5 years',
    'kind_1':'Hyacinth Macaw'
    
}
'''
# Store all the pet dictionaries in a list called 'pets'

pets = [pet_one,pet_two,pet_three,pet_four,pet_five]

# Loop through the list of pets and print everything you know about each one.

print(f"-----------------------------------pet Information------------------------------------")

for pet in pets:
    # Print the kind of animal and the owner's name for the current pet.
    # Use .title() for clean output and f-strings for easy embedding of variables.
    
    print(f"\nKind of animal: {pet['kind'].title()}")
    print(f"Owner's name: {pet['owner'].title()}")
    print(f"Pet's age: {pet['dog_age'].title()}")
    print(f"Pet's age: {pet['kind_1'].title()}")
    '''
    
#------------------------------------------5-9-.---------------------------------------------
# Favorite Places: Make a dictionary called favorite_places. Think of three
#names to use as keys in the dictionary, and store one to three favorite places for
#each person. To make this exercise a bit more interesting, ask some friends to
#name a few of their favorite places. Loop through the dictionary, and print each
#person’s name and their favorite places.
#---------------------------------------------------------------------------------------------

'''
favourite_place_one = {
    'place': 'Makkah',
    'Country': 'Saudia Arabia',
    'Distance': '3653km'
}

favourite_place_two = {
    'place': 'Madinah',
    'Country': 'Saudia Arabia',
    'Distance': '3512km'
}

favourite_place_three = {
    'place': 'Singapore',
    'Country': 'Singapore', # Corrected country from 'Saudia Arabia'
    'Distance': '4900km'
}

# The list of dictionaries is correct.
places = [favourite_place_one, favourite_place_two, favourite_place_three]

# Loop through the list of dictionaries. The variable 'place_dict' holds one dictionary at a time.
print("--- My Favourite Places ---")
for place_dict in places:
    # Print the main place name first.
    print(f"\nPlace: {place_dict['place'].title()}")

    # Use a nested loop to print the details (Country, Distance) in a key-value format.
    # The .items() method is necessary to loop through a dictionary.
    for key, value in place_dict.items():
        # Skip the 'place' key since we already printed it as a heading
        if key != 'place':
            # Print the key and its corresponding value, capitalized where appropriate.
            print(f"\t{key.title()}: {value.title()}")
      '''  
            
#-----------------------------------------5-10------------------------------------------------.
# Favorite Numbers: Modify your program from Exercise 6-2 (page 98) so
#each person can have more than one favorite number. Then print each person’s
#name along with their favorite numbers.
#---------------------------------------------------------------------------------------------

'''
# Modify the dictionary so each person's value is a list of favorite numbers.
favorite_numbers = {
    'jen': [4, 12, 17],
    'sarah': [7],
    'edward': [42, 100],
    'phil': [1, 9, 11, 23],
    'mike': [8, 16],
}

# Loop through the dictionary's key-value pairs (name and list of numbers).
for name, numbers in favorite_numbers.items():
    # Print the person's name as a header.
    print(f"\n{name.title()}'s favorite numbers are:")

    # Use a nested loop to iterate through the list of numbers for the current person.
    for number in numbers:
        # Print each number, indented for neatness.
        print(f"\t{number}")
'''

#----------------------------------------5-11.------------------------------------------------
# Cities: Make a dictionary called cities. Use the names of three cities as
#keys in your dictionary. Create a dictionary of information about each city and
#include the country that the city is in, its approximate population, and one fact
#about that city. The keys for each city’s dictionary should be something like
#country, population, and fact. Print the name of each city and all of the information 
# you have stored about it.
#-----------------------------------------------------------------------------------------------

# Create the main dictionary called 'cities'.
# Keys are city names, and values are dictionaries of information.
cities = {
    'tokyo': {
        'country': 'japan',
        'population': '13,960,000',
        'fact': 'It is the most populous metropolitan area in the world.',
    },
    
    'paris': {
        'country': 'france',
        'population': '2,141,000',
        'fact': 'The Eiffel Tower was originally intended as a temporary exhibit.',
    },
    
    'lahore': {
        'country': 'pakistan',
        'population': '13,090,000',
        'fact': 'It is often referred to as the cultural heart of Pakistan.',
    }
}

# Loop through the main 'cities' dictionary.
for city, info in cities.items():
    # Print the name of the city as a header.
    print(f"\n--- City: {city.title()} ---")
    
    # Use a nested loop to access the key-value pairs in the 'info' dictionary
    # (country, population, fact).
    for key, value in info.items():
        # Print the detail type (key) and the corresponding value.
        # Use .title() for a clean key, but leave the fact as it is.
        if key == 'fact':
            print(f"\t{key.title()}: {value}")
        else:
            print(f"\t{key.title()}: {value.title()}")


#-----------------------------------------5-12.-----------------------------------------------
# Extensions: We’re now working with examples that are complex enough
#that they can be extended in any number of ways. Use one of the example programs from
# this chapter, and extend it by adding new keys and values, changing the context of the
# program, or improving the formatting of the output.
#---------------------------------------------------------------------------------------------

# Extended dictionary for the Cities exercise (6-12)
cities = {
    'tokyo': {
        'country': 'japan',
        'population': '13,960,000',
        'fact': 'It is the most populous metropolitan area in the world.',
        'continent': 'asia',
        'currency': 'yen', # New Key
    },
    
    'paris': {
        'country': 'france',
        'population': '2,141,000',
        'fact': 'The Eiffel Tower was originally intended as a temporary exhibit.',
        'continent': 'europe',
        'currency': 'euro', # New Key
    },
    
    'lahore': {
        'country': 'pakistan',
        'population': '13,090,000',
        'fact': 'It is often referred to as the cultural heart of Pakistan.',
        'continent': 'asia',
        'currency': 'rupee', # New Key
    }
}

# Loop through the main 'cities' dictionary to print all information.
print("--- Global City Travel Guide ---")
for city, info in cities.items():
    # Use a separator for better visual formatting
    print("-" * 30)
    
    # Print the city name clearly as a main heading
    print(f"✈️ DESTINATION: {city.upper()}")
    
    # Nested loop to access and print all details
    for key, value in info.items():
        # Handle the 'fact' differently to preserve sentence case
        if key == 'fact':
            print(f"  💡 Fact: {value}")
        # Capitalize other keys/values for neatness
        else:
            print(f"  {key.title()}: {value.title()}")

print("-" * 30)


