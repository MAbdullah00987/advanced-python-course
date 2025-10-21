

#A Simple Dictionary
'''
python_version = {'version_3.1' : 'Update Features ', 
                  'version_3.2': 'Old features and performance issues' }

print(python_version['version_3.1'])
print(python_version['version_3.2'])

#Working with Dictionaries

alien_0 = {'color': 'green', 'points': 5}
cars_speed = {'BMW_Top_Speed': '300KPH','Porsche_Top_Speed': '310KPH'}
Bikes_Speed = {'H2R_Top_Speed' : '400KPH','S1000RR_Top_Speed': '350KPH' }

print(alien_0['color'],alien_0['points'])
print(cars_speed['BMW_Top_Speed'],cars_speed['Porsche_Top_Speed'])
print(Bikes_Speed['H2R_Top_Speed'],Bikes_Speed['S1000RR_Top_Speed'])

#A key-value pair is a set of values associated with each other. When you
#provide a key, Python returns the value associated with that key. Every key is
#connected to its value by a colon, and individual key-value pairs are separated
#by commas. You can store as many key-value pairs as you want in a dictionary.
#The simplest dictionary has exactly one key-value pair, as shown in this
#modified version of the alien_0 dictionary:
#alien_0 = {'color': 'green'}
'''

#Accessing Values in a Dictionary

#To get the value associated with a key, give the name of the dictionary and
#then place the key inside a set of square brackets, as shown here:
#alien_0 = {'color': 'green'}
#print(alien_0['color'])

#Adding New Key-Value Pairs

#Let’s add two new pieces of information to the alien_0 dictionary: the
#alien’s x- and y-coordinates, which will help us display the alien at a particular position on the screen. Let’s place the alien on the left edge of the
#screen, 25 pixels down from the top. Because screen coordinates usually
#start at the upper-left corner of the screen, we’ll place the alien on the left
#edge of the screen by setting the x-coordinate to 0 and 25 pixels from the
#top by setting its y-coordinate to positive 25, as shown here:

'''
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)
alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)

Gpu_Rtx_5090 = {'color': 'white', 'Model': '2025','Specs': '24gb Card'}

print(Gpu_Rtx_5090)

Gpu_Rtx_5090['x_position'] = 10
Gpu_Rtx_5090['y_position'] = 20

print(Gpu_Rtx_5090['x_position'],Gpu_Rtx_5090['y_position'])
'''

#Starting with an Empty Dictionary

'''
Speakers_0 = {}

Speakers_0['color': 'white','model','2025']
print(Speakers_0)

#We first define an empty alien_0 dictionary, and then add color and
#point values to it. The result is the dictionary we’ve been using in previous
#examples:
#{'color': 'white', 'model': 2025}

'''

#Modifying Values in a Dictionary

'''
#To modify a value in a dictionary, give the name of the dictionary with the
#key in square brackets and then the new value you want associated with
#that key. For example, consider an alien that changes from green to yellow
#as a game progresses:

Speakers_color = {'color': 'White'}
Speakers_model = {'Year':'2025'}
print(f"The Colour of new Speakers is {Speakers_color['color']}.")
print(f"The model of my new Speakers is {Speakers_model['Year']}")
'''

'''
#For a more interesting example, let’s track the position of an Car that
#can move at different speeds. We’ll store a value representing the car’s
#current speed and then use it to determine how far to the right the car
#should move:

BMW_M3GTR = {'x_position' : '10','y_position': '20','speed': 'Medium'}
print(f"Originial position : {BMW_M3GTR['x_position']}")

#Move the car to the right 
#Determine how far to move the car based on it speed 

if BMW_M3GTR['speed'] == 'slow':
    x_increment = 1
    
elif BMW_M3GTR['speed'] == 'medium':
 x_increment = 2
    
else:
 x_increment = 3
 
 # The new speed is the old speed plus the increment.
 BMW_M3GTR['x_position'] = BMW_M3GTR['x_position'] + x_increment
 
 print(f"New_Speed: {BMW_M3GTR['x_position']}")
 
'''

#Removing Key-Value Pairs
'''
Speakers_0 = {'color': 'white','model':'2025'}

del Speakers_0['model']
print(Speakers_0)
'''
'''
#The del statement 1 tells Python to delete the key 'points' from the
#dictionary alien_0 and to remove the value associated with that key as well.
#The output shows that the key 'points' and its value of 5 are deleted from
#the dictionary, but the rest of the dictionary is unaffected:

#A Dictionary of Similar Objects

favorite_languages = {
 'jen': 'python',
 'sarah': 'c',
 'edward': 'rust',
 'phil': 'python',
 }
language = favorite_languages['sarah'].title()
print(f"Sarah's favorite language is {language}.")

#To see which language Sarah chose, we ask for the value at:
#favorite_languages['sarah']
#We use this syntax to pull Sarah’s favorite language from the dictionary 1
#and assign it to the variable language. Creating a new variable here makes for a
#much cleaner print() call. The output shows Sarah’s favorite language:
#Sarah's favorite language is C

'''

#Using get() to Access Values

#Let’s see what happens when you ask for the point value of an alien that
#doesn’t have a point value set:
#alien_no
#_points.py
#alien_0 = {'color': 'green', 'speed': 'slow'}
#print(alien_0['points'])
#This results in a traceback, showing a KeyError:
#Traceback (most recent call last):
# File "alien_no_points.py", line 2, in <module>
# print(alien_0['points'])
# ~~~~~~~^^^^^^^^^^
#KeyError: 'points'
#You’ll learn more about how to handle errors like this in general in
#Chapter 10. For dictionaries specifically, you can use the get() method to set
#a default value that will be returned if the requested key doesn’t exist.
#The get() method requires a key as a first argument. As a second optional
#argument, you can pass the value to be returned if the key doesn’t exist:
#alien_0 = {'color': 'green', 'speed': 'slow'}
#point_value = alien_0.get('points', 'No point value assigned.')
#print(point_value)
#If the key 'points' exists in the dictionary, you’ll get the corresponding value. If it doesn’t, you get the default value. In this case, points doesn’t
#exist, and we get a clean message instead of an error:
#No point value assigned.


#Looping Through a Dictionary

#Looping Through All Key-Value Pairs

#Before we explore the different approaches to looping, let’s consider a new
##dictionary designed to store information about a user on a website. The
#following dictionary would store one person’s username, first name, and
#last name:
'''
user_0 = {
 'username': 'efermi',
 'first': 'enrico',
 'last': 'fermi',
 }
'''
#You can access any single piece of information about user_0 based
#on what you’ve already learned in this chapter. But what if you wanted to
#see everything stored in this user’s dictionary? To do so, you could loop
#through the dictionary using a for loop:
'''
for key, value in user_0.items():
 print(f"\nKey: {key}")
 print(f"Value: {value}")
'''
'''
favourite_languages = {
   'Jen' : 'Python' ,
   'Sarah': 'C++',
   'Edward': 'Rust',
   'Phil': 'Django'
}

for name, language in favourite_languages.items():
    print(f"{name.title()}'s favourite language is {language.title()}.")
    
  '''
  #Looping Through All the Keys in a Dictionary  
  
'''
favourite_items = {
      'Jen' : 'Gaming Pc',
      'Sarah' : 'BMW',
      'Edward' : 'Porsche',
      'Phil' : 'Lamborgini'
  }

for name, items in favourite_items.items():
 print(f"{name.title()},s favourite items are {items.title()}.")
 '''

#This code tells Python to loop through each key-value pair in the dictionary. As it works through each pair the key is assigned to the variable
#name, and the value is assigned to the variable language. These descriptive
#names make it much easier to see what the print() call is doing.

#Looping Through All the Keys in a Dictionary

#The keys() method is useful when you don’t need to work with all of the values in a dictionary.
#Let’s loop through the favorite_languages dictionary and
#print the names of everyone who took the poll:
  
'''
favourite_things = {
    'jen': 'speaker',
    'sarah': 'pc',
    'edward': 'rust',
    'phil': 'python'
}

# The loop must use the .items() method to iterate through key-value pairs.
# The .title() method is removed from the dictionary name.
for name, thing in favourite_things.items():
    # Print the name and the favorite thing, using .title() for neat capitalization.
    print(f"{name.title()}'s favorite thing is {thing.title()}")
    
    '''
    
#Looping Through a Dictionary’s Keys in a Particular Order

'''
favorite_list_items = {
    'jen': ['PC', 'Speakers', 'Monitor'],
    'sarah': ['C', 'C++', 'Python'],
    'edward': ['Rust', 'Django', 'NumPy'],
    'phil': ['Python', 'HuggingFace']
}

for name, items in favorite_list_items.items():
    print(f"{name.title()}'s favorite list items are: {', '.join(items)}.")
    
  '''
  
#Looping Through All Values in a Dictionary
'''

#If you are primarily interested in the values that a dictionary contains, you
#can use the values() method to return a sequence of values without any
#keys. For example, say we simply want a list of all languages chosen in our
#programming language poll, without the name of the person who chose
#each language:
favorite_languages = {
 'jen': 'python',
 'sarah': 'c',
 'edward': 'rust',
 'phil': 'python',
 }
print("The following languages have been mentioned:")
for language in favorite_languages.values():
 print(language.title())
    '''

#Nesting
#Sometimes you’ll want to store multiple dictionaries in a list, or a list of
##items as a value in a dictionary. This is called nesting. You can nest dictionaries inside
# a list, a list of items inside a dictionary, or even a dictionary inside
#another dictionary. Nesting is a powerful feature, as the following examples
#will demonstrate.
    
#A List of Dictionaries

#The alien_0 dictionary contains a variety of information about one alien,
#but it has no room to store information about a second alien, much less a
#screen full of aliens. How can you manage a fleet of aliens? One way is to
#make a list of aliens in which each alien is a dictionary of information about
#that alien. For example, the following code builds a list of three aliens:

'''
#First Example
alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}

aliens = [alien_0,alien_1,alien_2]
for alien in aliens:
        print(alien)
#Second Example

books_1 = {'title' : 'Ai', 'pages' : '500' }
books_2 = {'title': 'Python','pages': '490' }
books_3 = {'title': 'C++','pages': '480'}

books = [books_1,books_2,books_3]
for book in books:
    print(book)

#Third Example

GPU_1 = {'color':'white','specs':'24GB'}
GPU_2 = {'color':'Black','specs':'12GB'}
GPU_3 = {'color':'Blue','specs':'8GB'}

GPUS = []

#Make 30 Gpus

for GPUS_number in range(5000):
    new_gpu = {'color': 'green','specs':'24gb','resolution':'8k'}
    GPUS.append(new_gpu)
    
    # Show the first 5 GPUS.
    for gpu in GPUS[:5]:
        print(gpu)
        print(f"----------******---------{gpu}")
        print(f"Total number of aliens: {len(aliens)}")
        
        '''
    #Fourth Example
'''
mobile_1 = {'color': 'black','Specs': '512gb'}
mobile_2 = {'color': 'white','Specs': '256gb'}
mobile_3 = {'color': 'Grey','Specs': '128gb'}
    
mobile = []
    
    #make 30 mobile 
    
for mobile_number in range(5000000000):
        mobiles = [mobile_1,mobile_2,mobile_3]
        mobile.append(mobiles)
        
       # Show the first 5 mobiles. 
for mobiless in mobile:
        print(mobiless)
        print(f"------------====================={mobiless}")
        print(f"Total number of aliens :{len(mobiless)}")
        
        '''
        
    #A Dictionary in a Dictionary
users = {
 'aeinstein': {
 'first': 'albert',
 'last': 'einstein',
 'location': 'princeton',
 },
 'mcurie': {
 'first': 'marie',
 'last': 'curie',
 'location': 'paris',
 },
 }

for username, user_info in users.items():
 print(f"\nUsername: {username}")
full_name = f"{user_info['first']} {user_info['last']}"
location = user_info['location']
print(f"\tFull name: {full_name.title()}")
print(f"\tLocation: {location.title()}")
    
    
    
        
        
        
    
