

#bicycles = ['trek', 'cannondale', 'redline', 'specialized']
#print(bicycles)

#10 Complex Examples of Using Lists in Python



#1. Filtering and Transforming Data with List Comprehension
''''
numbers = [1,2,3,4,5,6,7,8,9,10]

#create a new list list containing the squares of even numbers

squared_evens = [x**2 for x in numbers if x % 2 == 0]
print(squared_evens)

#Explanation:
#This single line of code replaces a multi-line for loop and if statement. It iterates 
#through numbers, filters for values where x % 2 == 0 (even numbers), and then calculates
#the square (x**2) for each of those numbers, storing the result in the new list squared
#_evens.

'''


#2. Using Nested Lists as a 2D Grid
'''
#Concept: A list can contain other lists, creating a nested structure that 
#is ideal for representing a grid, matrix, or a game board.

game_board = [    
             [ 'X', 'O', 'X'],
             [ 'X', 'O', 'X'],
             [ 'X', 'O', 'X']
             ]

# Accesing an element (e.g , the center)
center_piece = game_board [1] [1]
print(f"The center piece is: {center_piece}")

#Modifying an element
game_board[0][1] = 'X'
print(game_board[0])

#Explanation:
#This example demonstrates how to use lists to create a 2D data structure. 
#The first index game_board[1] selects the second nested list, and the second index [1] 
#selects the second element within that list, allowing you to easily access and modify 
#elements in the grid.

'''

#3. Storing and Accessing Objects

'''
Concept: Lists can hold instances of a class, allowing you to manage a collection of
objects and their properties.


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

# Create a list of Product objects
shopping_cart = [
    Product("Laptop", 1200),
    Product("Mouse", 25),
    Product("Keyboard", 75)
]

# Calculate the total price of all products in the cart
total_price = sum(item.price for item in shopping_cart)
print(f"Total price of items in cart: ${total_price}")

Why are lists used in Python?
Lists are one of the most versatile and fundamental data structures in Python. They are used
to store collections of items. The primary reasons for using lists are:

They are ordered: The items in a list have a defined order, which means you can access 
them by their position or index.

They are mutable: You can change, add, or remove elements from a list after it has been
created. This flexibility makes them perfect for dynamic data that might need to be modified.

They can store heterogeneous data: A single list can contain items of different data types, 
such as integers, strings, floats, and even other lists.

These characteristics make lists an excellent choice for a wide variety of programming tasks,
from storing simple collections of numbers to building complex data structures.

'''
#10 Complex Examples of Using Lists in Python
#1. Filtering and Transforming Data with List Comprehension
'''

#Concept: List comprehensions provide a concise way to create a new list from an existing
#one by applying a filter and a transformation.



numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Create a new list containing the squares of only the even numbers
squared_evens = [x**2 for x in numbers if x % 2 == 0]
print(squared_evens)
#Explanation:
#This single line of code replaces a multi-line for loop and if statement. It iterates 
#through numbers, filters for values where x % 2 == 0 (even numbers), and then calculates 
#the square (x**2) for each of those numbers, storing the result in the new list squared_evens.

numbers_s = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,14,155,15,116]
# Creste a new list containing the sqauares of only even even numbers 

squared_odds = [y**2 for y in numbers_s if y % 2 == 0  ]
print(squared_odds)
#This single of code replaces a multiline for and if statement . it iterates through
#numbers,filter for values wheere y % 2 == 0 (odd numbers), and then calculates 
# the sqaures of (y **2) for each of these numbers , storing te list in the new list 
# squared_evens.
 '''


#2. Using Nested Lists as a 2D Grid
'''
#Concept: A list can contain other lists, creating a nested structure that is ideal for
#representing a grid, matrix, or a game board.


# A Tic-Tac-Toe board represented as a nested list

game_board = [
    ['X', 'O', 'X'],
    ['O', 'O', 'X'],
    ['X', 'X', 'O']
]

# Accessing an element (e.g., the center)
center_piece = game_board[1][1]
print(f"The center piece is: {center_piece}")

# Modifying an element
game_board[0][1] = 'X'
print(game_board[0])
print(game_board[1])


game_board_2 = [['X', 'X', 'X'], ['Y', 'Y', 'Y'], ['X', 'X', 'X']]

# Accessing an element (e.g., the center)
center_piece_2 = game_board_2[1][1]
print(f"The center piece is: {center_piece_2}")

game_board_2[0][1] = 'X'
print(game_board_2[0])
print(game_board_2[1])
'''

#Explanation:
#This example demonstrates how to use lists to create a 2D data structure. The first index 
#game_board[1] selects the second nested list, and the second index [1] selects the second 
#element within that list, allowing you to easily access and modify elements in the grid.



#3. Storing and Accessing Objects
'''
#Concept: Lists can hold instances of a class, allowing you to manage a collection of objects
#and their properties.

#Python

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

# Create a list of Product objects
shopping_cart = [
    Product("Laptop", 1200),
    Product("Mouse", 25),
    Product("Keyboard", 75)
]

# Calculate the total price of all products in the cart
total_price = sum(item.price for item in shopping_cart)
print(f"Total price of items in cart: ${total_price}")


shoppping_cart_2 = [
    Product("LCD",1200),
    Product("Speakar",200),
    Product("Charger",100)
]

#Calculate the total price of all products n the cart
total_price_2 = sum(item.price for item in shopping_cart)
print(f"Total price in the cart : ${total_price_2}")


##Explanation:
#The shopping_cart list stores three Product objects. You can iterate through the list and
#use the dot notation (.price) to access the attributes of each object, making it easy 
#to perform calculations on the entire collection.
'''

#4. Iterating with zip() and enumerate()

'''

#Concept: Combining zip() and enumerate() allows you to iterate over multiple lists in
#parallel while keeping track of the index, which is useful for complex data processing.

names = ["Alice", "Bob", "Charlie"]
scores = [95, 88, 92]

# Pair names and scores and add an index for each entry
for index, (name, score) in enumerate(zip(names, scores)):
    print(f"Rank {index + 1}: {name} scored {score}.")
    
#Explanation:
#zip(names, scores) creates pairs of (name, score). enumerate() then adds an index to each 
#pair. The loop unpacks both the index and the pair, allowing you to print a formatted string
#that includes all three pieces of information.

names_1 = [ "Ali", "Andy", "Abdullah"]
scores_1 = [67,69,72]

#pair names and scores and add an index for each entry 
for index , (names_1,scores_1) in enumerate(zip(names_1,scores_1)):
    print(f"Rank {index + 1}: {names_1} scored {scores_1}.")
    '''


#5. Sorting a List of Dictionaries


#Concept: You can sort a list of dictionaries based on the value of a specific key, which
#is a common task in data manipulation.

#Python

'''
students = [
    {'name': 'Alice', 'grade': 85},
    {'name': 'Bob', 'grade': 92},
    {'name': 'Charlie', 'grade': 78}
]

# Sort the list by 'grade' in ascending order
students_sorted_by_grade = sorted(students, key=lambda student: student['grade'])
print(students_sorted_by_grade)


students_2 = [
    {'name': 'Ali' , 'grade' : 89},
    {'name': 'Charlotte', 'grade' : 79 },
    {'name': 'Billy', 'grade' : 79}
]

students_sorted_by_grade_2 = sorted(students_2,key=lambda student: student['grade'])
print(students_sorted_by_grade_2)




#Explanation:
#The sorted() function returns a new sorted list. The key parameter uses a lambda function
#to specify the value to sort by. The lambda function lambda student: student['grade'] tells
#the sorted() function to use the 'grade' value of each dictionary as the basis for
#sorting.

'''

#6. Using a List as a Stack

#Concept: A list can mimic a stack, a data structure where the last item added is the first
#one to be removed (LIFO: Last-In, First-Out).

'''
# LIFO: Last-In, First-Out
browser_history = []
browser_history.append("google.com")
browser_history.append("youtube.com")
browser_history.append("wikipedia.org")
print(f"Current history: {browser_history}")

# Go back to the previous page
current_page = browser_history.pop()
print(f"Going back from: {current_page}")
print(f"Current history after pop: {browser_history}")
#Explanation:
#append() adds an item to the end of the list (the "top" of the stack). pop() removes and
#returns the last item that was added, which is the desired behavior for a stack.

firefox_history = []
firefox_history.append("y2mate.com")
firefox_history.append("yt5s.com")
firefox_history.append("Spotify.com")

#Go back from previous page

current_page = firefox_history.pop()
print(f"Going back from: {current_page} ")
print(f"Current history after pop: {firefox_history}")
#Explanation:
#append() adds an item to the end of the list (the "top" of the stack). pop() removes and
#returns the last item that was added, which is the desired behavior for a stack.


'''



#7. Using a List as a Queue

'''

#Concept: With the help of pop(0), a list can also act as a queue, a data structure where 
#the first item added is the first one to be removed (FIFO: First-In, First-Out).

# FIFO: First-In, First-Out
task_queue = []
task_queue.append("Task A")
task_queue.append("Task B")
task_queue.append("Task C")
print(f"Current queue: {task_queue}")

# Process the next task
next_task = task_queue.pop(0)
print(f"Processing: {next_task}")
print(f"Current queue after pop(0): {task_queue}")



task_queue_02 = []
task_queue_02.append("Task A")
task_queue_02.append("Task B")
task_queue_02.append("Task C")

print(f"Current Queue number 2 after pop : {task_queue}")

#process the next task 
next_task_02 = task_queue_02.pop(1)
print(f"Processing: {next_task}")
print(f"Curent_queue_after_pop(0):{task_queue_02}")



#Explanation:
#While append() adds to the end, pop(0) removes the item at index 0 (the "front" of the queue)
#. This combination simulates a queue, which is useful for managing tasks in the order 
#they were received.
'''

#8. Slicing with a Step
'''
#Concept: Slicing is a powerful way to get a subset of a list. Adding a third parameter 
#(the "step") allows for more complex patterns.

numbers = list(range(10)) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# Get every second element
every_second = numbers[::2]
print(f"Every second element: {every_second}")

# Get elements in reverse order
reversed_list = numbers[::-1]
print(f"Reversed list: {reversed_list}")

#Explanation:
#[::2] takes a slice from the beginning to the end, skipping every other element. [::-1] 
#takes a slice in reverse order. These compact slicing operations are highly efficient and
#expressive.
'''
#9. Flattening a Nested List
'''

#Concept: Flattening a list means converting a list of lists into a single, one-dimensional
#list.

#Python

nested_list = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
# Use a nested list comprehension to flatten the list
flattened_list = [item for sublist in nested_list for item in sublist]
print(flattened_list)
#Explanation:
#he nested list comprehension [item for sublist in nested_list for item in sublist] is a
# powerful one-liner. The outer loop iterates through the nested_list, and the inner loop
# iterates through each sublist, adding each item to the new flattened_list.

nested_lists = [[1,2,3],[4,5,6],[7,8,9],[0,9,8]]
#use a nested list comprehension to flatten the list 
flattened_lists = [item for sublist in nested_lists for item in sublist]
print(flattened_lists)

'''
#10. Merging Two Sorted Lists

'''
#Concept: Merging two sorted lists into a single sorted list is a common algorithm and a
# great way to showcase list manipulation.

#Python

list1 = [1, 5, 8]
list2 = [2, 4, 7, 9]

merged_list = []
i, j = 0, 0

# Loop until one of the lists is exhausted
while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        merged_list.append(list1[i])
        i += 1
    else:
        merged_list.append(list2[j])
        j += 1

# Append remaining elements from the non-exhausted list
merged_list.extend(list1[i:])
merged_list.extend(list2[j:])

print(merged_list)
#Explanation:
#This code manually merges two lists by comparing elements and appending the smaller one
# to the new list. This is a more complex approach than simply concatenating and sorting,
# as it is often more efficient for large, already-sorted lists.



list3 = [1,4,7,9]
list4 = [3,5,6,8]

merged_lists = []
i,j = 0,0

#loop until one of the list is exhausted

while i < len(list3) and j < len(list4):
    if list3[i] < list4[j]:
        merged_lists.append(list3[i])
        i += 1
    else:
        merged_lists.append(list4[j])
        j += 1
        
   # Append remaining elements from the non exhausted list
merged_lists.extend(list3[i:])
merged_lists.extend(list4[j:])
   
print(merged_lists)
        
'''


# Accessing Elements in a List
'''
#bicycles = ['trek', 'cannondale', 'redline', 'specialized']
#print(bicycles[3])  # Prints the first element: 'trek'

# Optionally, print all elements to show the list works
#for bike in bicycles:
 #   print(bike)
 
 
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[1].title())

#This example produces the same output as the preceding example,
#except 'Trek' is capitalized.
'''

#Index Positions Start at 0, Not 1

'''
#Python considers the first item in a list to be at position 0, not position 1. 

#The following asks for the bicycles at index 1 and index 3:
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[1])
print(bicycles[3])
print(bicycles[0])
print(bicycles[2])

#This code returns the second and fourth bicycles in the list:
#cannondale
#specialized
#trek
#redline

#Python has a special syntax for accessing the last element in a list. If you
#ask for the item at index -1, Python always returns the last item in the list:
#he index -2 returns the second item from the end of the list,
#the index -3 returns the third item from the end, and so forth.

bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[-1])
print(bicycles[-3])
print(bicycles[-0])
print(bicycles[-2])

'''
#Using Individual Values from a List
'''
#You can use individual values from a list just as you would any other variable. For example, 
#you can use f-strings to create a message based on a
#value from a list.

bicycles = ['trek','rest','redline','specalized','mercedes' ]

message = f"My first bike is : {bicycles[1].title()}."
print (message)
'''

#--------------------------------------3-1. -----------------------------------------------
# Names: Store the names of a few of your friends in a list called names. Print
#each person’s name by accessing each element in the list, one at a time.
'''
#chootiye_friends = ['Subhan','Sheikh','Chita','Jahaz']
#message_chootiye_friends = f"One of my past ex Chootiye friends are : {chootiye_friends[0],chootiye_friends[2],chootiye_friends[3],chootiye_friends[1]}."
#print(message_chootiye_friends)
'''


#--------------------------------------3-2.-------------------------------------------------
# Greetings: Start with the list you used in Exercise 3-1, but instead of just
#printing each person’s name, print a message to them. The text of each message should be the same, but each message should be personalized with the
#person’s name.

'''
#clean way
chootiye_friends = ['Subhan','Chita','JHaz','Sheikh']
for friend in chootiye_friends:
    print(f"Hello, {chootiye_friends[0]}! Hope you you had a rough fucking day")
    
#complex way
    chootiye_friends_2 = ['Subhan','Chita','JHaz','Sheikh']
    messages = [f"Hello, {friend}! Hope you had had a fucking rough day." for friend in chootiye_friends_2]
    for message in messages:
        print(message)

'''

#-------------------------------------------3-3.----------------------------------------
# #Your Own List: Think of your favorite mode of transportation, such as a
#motorcycle or a car, and make a list that stores several examples. Use your list
#to print a series of statements about these items, such as “I would like to own a
#Honda motorcycle.”
'''
# Create a list of my favorite modes of transportation
transportation = ["Honda motorcycle", "Tesla car", "Boeing 747 airplane"]

# Print a statement about each item in the list
print(f"I would like to own a {transportation[0]}.")
print(f"A {transportation[1]} is an amazing car.")
print(f"I dream of flying in a {transportation[2]}.")


transportation_2 = ["BMW S1000 RR" , "Ducatti Penigalle V4S" , "Kawasaki H2R", "Yamaha R6"]
print(f"I Would like to use it for daily use {transportation_2[0]}.")
print(f"{transportation_2[1]} is noice bike that has high power .")
print(f"I dream of riding {transportation_2[2]} Its fastest in the world. ")
print(f"{transportation_2[3]} was a noice bike")

#How It Works:

#transportation = [...]: This line creates a list named transportation that holds three
#different strings. Each string is an item in the list.

#print(...): Each print statement uses an f-string to embed an element from the list into a 
#sentence.

#transportation[0]: This syntax accesses the first element in the list, which is
#"Honda motorcycle". Remember, Python lists are zero-indexed, meaning the first item 
#is at index 0.

#transportation[1]: This accesses the second element, "Tesla car".

#transportation[2]: This accesses the third element, "Boeing 747 airplane".

#This method allows you to easily generate a series of unique messages by simply changing
#the value of the index you access.

'''

#Modifying, Adding, and Removing Elements


#Modifying Elements in a List
'''

motorcycles = ['Honda' , 'Yamaha', 'Suzuki']

print(motorcycles)

motorcycles[0] = 'ducatti'
print(motorcycles)

#Here we define the list motorcycles, with 'honda' as the first element.
#Then we change the value of the first item to 'ducati'. The output shows
#that the first item has been changed, while the rest of the list stays the same:
#['honda', 'yamaha', 'suzuki']
#['ducati', 'yamaha', 'suzuki']
#You can change the value of any item in a list, not just the first item.
'''

#Adding Elements to a List
'''
#You might want to add a new element to a list for many reasons. For
#example, you might want to make new aliens appear in a game, add new
#data to a visualization, or add new registered users to a website you’ve
#built. Python provides several ways to add new data to existing lists.

#Appending Elements to the End of a List

#The simplest way to add a new element to a list is to append the item to the
#list. When you append an item to a list, the new element is added to the end
#of the list. Using the same list we had in the previous example, we’ll add the
#new element 'ducati' to the end of the list:

motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
motorcycles.append('ducati')
print(motorcycles)

graphic_cards = ['Nvidia RTX 5090', 'Nvidia GTX 1070', "Nvidia 4090 Ti" , 'AMD ']

print(graphic_cards)
graphic_cards.append('Nvidia RTX 5090')
graphic_cards.append("Nvidia RTX 5060")
print(graphic_cards)

#Here the append() method adds 'Nvidia 5090' to the end of the list, without
#affecting any of the other elements in the list:



#The append() method makes it easy to build lists dynamically. For example,
#you can start with an empty list and then add items to the list using a series
#of append() calls. Using an empty list, let’s add the elements 'honda', 'yamaha',
#and 'suzuki' to the list:

graphics_cards = []
graphics_cards.append('Nvidia RTX 5090')
graphics_cards.append('Nvidia RTX 5080')
graphics_cards.append('Nvidia RTX 5070')
graphic_cards.append('Nvidia RTX 5060')

print(graphics_cards)

#Building lists this way is very common, because you often won’t know
#the data your users want to store in a program until after the program is
##running. To put your users in control, start by defining an empty list that
#ill hold the users’ values. Then append each new value provided to the list
#you just created.

'''

#Inserting Elements into a List
'''
#You can add a new element at any position in your list by using the insert()
#method. You do this by specifying the index of the new element and the
#value of the new item:


motorcycles = ['honda', 'yamaha', 'suzuki']
motorcycles.insert( 0,'ducati')
print(motorcycles)


graphics_cards = ['RTX 5090', 'RTX 5080', 'RTX 5070', 'RTX 5060']
graphics_cards.insert(4,'RTx 4090')
print (graphics_cards)

#This operation shifts every other value in the list one position to the
#right.
'''


#Removing Elements from a List

'''
#You can remove an item according to its
#position in the list or according to its value.

graphics_cards = ['RTX 5090', 'RTX 5080', 'RTX 5070', 'RTX 5060']
graphics_cards.insert(4,'RTx 4090')
#Removing an Item Using the del Statement
del graphics_cards[0]
del graphics_cards[1]
#The second motorcycle is deleted from the list:
print(graphics_cards)
#If you know the position of the item you want to remove from a list, you can
#use the del statement:

'''

#Removing an Item Using the pop() Method

'''
graphics_cards = ['RTX 5090', 'RTX 5080', 'RTX 5070', 'RTX 5060']
print(graphics_cards)

popped_graphics_cards = graphics_cards.pop()
print(graphics_cards)
print(f"I want to buy this one {popped_graphics_cards}.")

#Explanation
#We start by defining and printing the list motorcycles 1. Then we pop a
#value from the list, and assign that value to the variable popped_motorcycle 2.
#We print the list 3 to show that a value has been removed from the list.
#Then we print the popped value 4 to prove that we still have access to the
#value that was removed.

'''

#Popping Items from Any Position in a List

'''
#You can use pop() to remove an item from any position in a list by including
#the index of the item you want to remove in parentheses:
#motorcycles = ['honda', 'yamaha', 'suzuki']

graphics_cards = ['RTX 5090', 'RTX 5080', 'RTX 5070', 'RTX 5060']
first_owned = graphics_cards.pop[0]

print(f"I want to buy ths one {first_owned.title()}.")

'''

#Removing an Item by Value
'''
#Sometimes you won’t know the position of the value you want to remove
#from a list. If you only know the value of the item you want to remove, you
#can use the remove() method.

#For example, say we want to remove the value 'RTX 5060' from the list of

fav_games= ['God Of War', 'Batman Arkhum Knight' , 'Forza','NFS']
print(fav_games)
fav_games.remove('God Of War')
print(fav_games)

#Here the remove() method tells Python to figure out where 'ducati'
#appears in the list and remove that element:
    
#['God Of War', 'Batman Arkhum Knight', 'Forza', 'NFS']
#['Batman Arkhum Knight', 'Forza', 'NFS']


#You can also use the remove() method to work with a value that’s being
#removed from a list. Let’s remove the value 'ducati' and print a reason for
#removing it from the list:

fav_PS5_games = ['Marvel Spiderman','Ghost Of Taushima','Ghost Of Youtei', 'The Last Of Us' , 'GTA6']
print(fav_PS5_games)

too_expensive_game = 'The Last Of Us'
fav_PS5_games.remove(too_expensive_game)
print(fav_PS5_games)
print(f"\n{too_expensive_game.title()} is too expensive for me.")


fav_Xbox_games = ['Halo 5 infinite' , 'Forza Horizon 5', 'Sea of thieves','7 fable', 'Arkham Knight']

print(fav_Xbox_games)

too_expensive_game = 'Halo 5 infinite'
fav_Xbox_games.remove(too_expensive_game)
print(fav_Xbox_games)
print(f"\n{too_expensive_game} is too expensive for me ")

#After defining the list 1, we assign the value 'ducati' to a variable
#called too_expensive 2. We then use this variable to tell Python which value
#to remove from the list 3. The value 'ducati' has been removed from
#the list 4 but is still accessible through the variable too_expensive, allowing us to print a statement about why we removed 'ducati' from the list of
#Solution:


#['Halo 5 infinite', 'Forza Horizon 5', 'Sea of thieves', '7 fable', 'Arkham Knight']
#['Forza Horizon 5', 'Sea of thieves', '7 fable', 'Arkham Knight']
#Halo 5 infinite is too expensive for me

#Note
#The remove() method deletes only the first occurrence of the value you specify. If there’s
##a possibility the value appears more than once in the list, you’ll need to use a loop
#to make sure all occurrences of the value are removed. You’ll learn how to do this in
#Chapter 7

'''

#Organizing a List
#Often, your lists will be created in an unpredictable order, because you
#can’t always control the order in which your users provide their data.
#Although this is unavoidable in most circumstances, you’ll frequently want
#to present your information in a particular order. Sometimes you’ll want
#Introducing Lists   43
#to preserve the original order of your list, and other times you’ll want to
#hange the original order. Python provides a number of different ways to
#organize your lists, depending on the situation.

'''
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)
'''

#The sort() method changes the order of the list permanently. The cars
##are now in alphabetical order, and we can never revert to the original order:
# Answer ['audi', 'bmw', 'subaru', 'toyota']

#You can also sort this list in reverse-alphabetical order by passing the
#argument reverse=True to the sort() method. The following example sorts
#the list of cars in reverse-alphabetical order:
'''
cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort(reverse=True)
print(cars)'''

#Again, the order of the list is permanently changed:
['toyota', 'subaru', 'bmw', 'audi']


#Sorting a List Temporarily with the sorted() Function

#The sorted() function lets you display your list
#in a particular order, but doesn’t affect the actual order of the list.
#Let’s try this function on the list of cars.
'''
cars = ['bmw', 'audi', 'toyota', 'subaru']
print("Here is the original list:")
print(cars)
print("\nHere is the sorted list:")
print(sorted(cars))
print("\nHere is the original list again:")
print(cars)
'''
'''
cars = ['bmw', 'audi', 'toyota', 'subaru']
print(cars)
cars.reverse()
print(cars)
'''


'''
#Avoiding Index Errors When Working with Lists

#There’s one type of error that’s common to see when you’re working with
#lists for the first time. Let’s say you have a list with three items, and you ask
#for the fourth item:

motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles[3])
#This example results in an index error:
#Traceback (most recent call last):
File "motorcycles.py", line 2, in <module>
print(motorcycles[3])

#IndexError: list index out of range
'''