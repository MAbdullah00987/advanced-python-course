

#--------------------------------------TRY IT YOURSELF--------------------------------------------
#---------------------------------------3-1.------------------------------------------------------ 
#Pizzas: Think of at least three kinds of your favorite pizza. Store these
##pizza names in a list, and then use a for loop to print the name of each pizza.
#• Modify your for loop to print a sentence using the name of the pizza,
#instead of printing just the name of the pizza. For each pizza, you should
#have one line of output containing a simple statement like I like pepperoni pizza.
#• Add a line at the end of your program, outside the for loop, that states
#how much you like pizza. The output should consist of three or more lines
#about the kinds of pizza you like and then an additional sentence, such as
#I really love pizza!
#-----------------=-----------------------------------=-------------------------------------------
'''
favourite_pizzas = ['Pepporoni Hot','Chicken Cheese','Chicken Tikka','Beef']

for Pizza in favourite_pizzas:
    print(f"{Pizza.title()}, I like Pepporoni Hot Pizza")
    
    print(f"I really love pizza , everyone loves pizza to hangout and spend some time together. \nPizza is a delicious and satisfying food that many people love. \nI appreciate how pizza brings people together for a great meal.\nThere's nothing quite like a slice of pizza to make a day better.")
    '''


#-----------------------------------------3-2.---------------------------------------------------- 
#Animals: Think of at least three different animals that have a common characteristic. Store the 
# names of these animals in a list, and then use a for loop to
#print out the name of each animal.
#• Modify your program to print a statement about each animal, such as A
#dog would make a great pet.
#• Add a line at the end of your program, stating what these animals have in#
#common. You could print a sentence, such as Any of these animals would
#make a great pet!
#--------------------------------------------------------------------------------------------------
'''
list_of_animals = ['Lion','Tiger','Leopard','Snowy lion']

for list in list_of_animals:
    print(f"{list.title()},These are animals that everyone are afraid off.")
    #Things that common in all these animals
print("Carnivores: They are all obligate carnivores, meaning their diet consists entirely of meat. \nRetractable Claws: They have sharp, retractable claws that are essential for hunting and climbing.\nHunting: They are all skilled hunters, typically killing their prey with a bite to the neck.")

'''

#----------------------------------------------3-3------------------------------------------------.
#Counting to Twenty: Use a for loop to print the numbers from 1 to 20,inclusive.
#--------------------------------------------------------------------------------------------------
'''
numbers = list(range(1,21))
print(numbers)
'''

#----------------------------------------------3-4.------------------------------------------------
#One Million: Make a list of the numbers from one to one million, and then
#use a for loop to print the numbers. (If the output is taking too long, stop it by
#pressing CTRL-C or by closing the output window.)
#--------------------------------------------------------------------------------------------------

'''
one_million = list(range(1,1000001))
print(one_million)
'''

#----------------------------------------------3-5.------------------------------------------------
#Summing a Million: Make a list of the numbers from one to one million, and
#then use min() and max() to make sure your list actually starts at one and ends
#at one million. Also, use the sum() function to see how quickly Python can add
#a million numbers.
#--------------------------------------------------------------------------------------------------

'''
one_million = list(range(1,1000001))
# Use min() to find the lowest number
print(f"The minimum numbers is: {min(one_million)}")
# Use max() to find the highest number
print(f"The maximum numbers is: {max(one_million)}")

# Use sum() to find the total of all numbers
total_sum = sum(one_million)
print(f"The sum of all the numbers is: {total_sum} ")
'''

#----------------------------------------------3-6.------------------------------------------------
#Odd Numbers: Use the third argument of the range() function to make a list
#of the odd numbers from 1 to 20. Use a for loop to print each number.
#--------------------------------------------------------------------------------------------------

'''
# Create a list of odd numbers from 1 to 20 using the third argument 
odd_numbers = list(range(1,21))

# Use a for loop to print each number in the list
for odd in odd_numbers:
    print(odd)
    
    '''
    

#----------------------------------------------3-7------------------------------------------------
#Threes: Make a list of the multiples of 3, from 3 to 30. Use a for loop to
#print the numbers in your list.
#--------------------------------------------------------------------------------------------------

'''
multiples_of_3 = list(range(3 , 31, 3))

for number in multiples_of_3:
 print(number)
'''

#-----------------------------------------------3-8------------------------------------------------.
#Cubes: A number raised to the third power is called a cube. For example,
#the cube of 2 is written as 2**3 in Python. Make a list of the first 10 cubes (that
#is, the cube of each integer from 1 through 10), and use a for loop to print out
#the value of each cube.
#--------------------------------------------------------------------------------------------------
'''
cubes = [value**3 for value in range(1, 11)]

for cube in cubes:
    print(cube)
'''
#------------------------------------------------3-9.---------------------------------------------
#Cube Comprehension: Use a list comprehension to generate a list of the first
#10 cubes.
#--------------------------------------------------------------------------------------------------

'''
cubes = [number**3 for number in range(1, 11)]

# You can print the list to see the result
print(cubes)
'''

#----------------------------------------3-10.-------------------------------------------------- 
#Slices: Using one of the programs you wrote in this chapter, add several
#lines to the end of the program that do the following:
#• Print the message The first three items in the list are:. Then use a slice to
#print the first three items from that program’s list.
##• Print the message Three items from the middle of the list are:. Then use a
#slice to print three items from the middle of the list.
#• Print the message The last three items in the list are:. Then use a slice to
#print the last three items in the list.
#---------------------------------------------------------------------------------------------------
'''
#a list of my favourite pizzas
favourite_pizzas = ['Pepproni', 'Chicken Tikka', 'Chicken Cheese','Malayi Botti','Veggie']

# --- Part 1: First Three Items ---
# Print a message and then use a slice to show the first three items.
# The slice [0:3] starts at index 0 and goes up to (but not including) index 3.
# You can also write this as [:3].

print("The first three items in the list are:")
print(favourite_pizzas[:3])

# --- Part 2: Three Items from the Middle ---
# Print a message and then use a slice to show three items from the middle.
# This slice starts at index 1 and goes up to (but not including) index 4,
# which gives us the middle three items from our 6-item list.
print("\nThree items from the middle of the list are:")
print(favourite_pizzas[1:4])

# --- Part 3: Last Three Items ---
# Print a message and then use a slice to show the last three items.
# Using a negative index like [-3] counts from the end of the list.
# The slice [-3:] starts at the third-to-last item and includes everything to the end.
print("\nThe last three items in the list are:")
print(favourite_pizzas[-3:])
'''

#-----------------------------------------3-11-----------------------------------------------------.
#My Pizzas, Your Pizzas: Start with your program from Exercise 4-1 (page 56).
#Make a copy of the list of pizzas, and call it friend_pizzas. Then, do the
#following:
# Add a new pizza to the original list.
#• Add a different pizza to the list friend_pizzas.
#• Prove that you have two separate lists. Print the message My favorite pizzas are:, and then use a for loop to print the first list. Print the message My
#friend’s favorite pizzas are:, and then use a for loop to print the second list.
#Make sure each new pizza is stored in the appropriate list.
#---------------------------------------------------------------------------------------------------
''''
#Create the original list list of pizzas
my_pizzas = ['pepperoni', 'margherita', 'bbq chicken']

# Make a copy of the original list
# The [:] slice creates a true copy, ensuring the new list is separate.
friend_pizzas = my_pizzas[:]

# Add a new pizza to your list
my_pizzas.append('sausage')

# Add a different pizza to your friend's list
friend_pizzas.append('hawaiian')

# Prove that you have two separate lists by printing them
print("My favorite pizzas are:")
for pizza in my_pizzas:
    print(pizza)

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)

'''

#---------------------------------------3-12.-------------------------------------------------------
#More Loops: All versions of foods.py in this section have avoided using
#for loops when printing, to save space. Choose a version of foods.py, and
#write two for loops to print each list of foods.
#---------------------------------------------------------------------------------------------------
'''
# A list of my favorite foods
my_foods = ['pizza', 'falafel', 'carrot cake']

# A copy of my list, which is a new and separate list
friend_foods = my_foods[:]

# Add a new food to my list
my_foods.append('cannoli')

# Add a different food to my friend's list
friend_foods.append('ice cream')

# Use a for loop to print my list of foods
print("My favorite foods are:")
for food in my_foods:
    print(food)

# Use a for loop to print my friend's list of foods
print("\nMy friend's favorite foods are:")
for food in friend_foods:
    print(food)
'''

#----------------------------------------3-13.-----------------------------------------------------
#===================================================================================================
#--------------------------------------------------------------------------------------------------
#Buffet: A buffet-style restaurant offers only five basic foods. Think of five
##simple foods, and store them in a tuple.
#• Use a for loop to print each food the restaurant offers.
#• Try to modify one of the items, and make sure that Python rejects the
#change.
#• The restaurant changes its menu, replacing two of the items with different
#foods. Add a line that rewrites the tuple, and then use a for loop to print
#each of the items on the revised menu.
#===================================================================================================    
    
'''
#define a tuple of five basic foods offered by buffet

#Define a tuple with five basic foods the buffet offers
foods = ("Pizza", "Burger", "Salad", "Pasta", "Soup")

#Use a for loop to print each food
print("Original menu:")
for food in foods:  # Loop through each item in the tuple
    print(food)     # Print the current food item

#Try to modify one of the items (this will cause an error, so we comment it out)
# foods[0] = "Sandwich"   # Tuples are immutable (can't be changed), Python will reject this

#The restaurant changes its menu (we create a NEW tuple to replace the old one)
# Let's say they replace "Pizza" and "Burger" with "Sushi" and "Steak"
foods = ("Sushi", "Steak", "Salad", "Pasta", "Soup")

#Use a for loop again to print the revised menu
print("\nRevised menu:")
for food in foods:  # Loop through the new tuple
    print(food)     # Print each updated food item
'''
        
#--------------------------------------------3-14.---------------------------------------------
#PEP 8: Look through the original PEP 8 style guide at https://python.org/
##dev/peps/pep-0008. You won’t use much of it now, but it might be interesting
#to skim through it.
#============================================####==============================================



#------------------------------------------3-15------------------------------------------------ 
#Code Review: Choose three of the programs you’ve written in this chapter
#and modify each one to comply with PEP 8.
#• Use four spaces for each indentation level. Set your text editor to insert four
#spaces every time you press the TAB key, if you haven’t already done so
#(see Appendix B for instructions on how to do this).
#• Use less than 80 characters on each line, and set your editor to show a
#vertical guideline at the 80th character position.
#• Don’t use blank lines excessively in your program files.
#==============================================================================================

#Example One

'''
favorite_pizzas = ['pepperoni', 'margherita', 'bbq chicken']


for pizza in favorite_pizzas:

 print("I really enjoy eating a delicious slice of " + pizza + " pizza whenever I get the chance.")


print("\nSeriously, I could eat pizza for every single meal of the day if I could.")

#According to PEP8

favourite_pizzas = ['pepperoni','margherita','bbq chicken']

for pizza in favourite_pizzas:
    print(f"I really enjoy wherever i eat delicicios slice of" + {pizza} + 
          "pizza whenerever i place my order at home.")
    
    print(f"If its healthy mean So i could eat pizza everyday.")
    '''
    
    #Example Two
'''
foods_i_like = ['sushi','tacos','pizza','burger','steak','pasta','dumplings','ice cream','chocolate cake','salad']

print("The first three items of the list are :")
print(foods_i_like[:3])

print("\nThe middle three items off the list are :")
print(foods_i_like[3:6])

print("\nThe last three items of the lists are :")
print(foods_i_like[6:9])


#According To PEP8
foods_i_like = [
    'sushi','tacos','pizza','burger','steak','pasta','dumplings','ice cream',
    'chocolate cake','salad'
]

print("The first three items of the list are :")
print(foods_i_like[:6])

print("\nThe middle three items of the lists are:")
print(foods_i_like[3:6])
    
print("\nThe last three items of the lit are:")
print(foods_i_like[6:9])
    '''
    
'''
#Example Three

all_the_cubed_numbers_from_one_to_ten = [value**3 for value in range(1,11)]

for cube in all_the_cubed_numbers_from_one_to_ten:
    print(cube)
    
#According to PEP8

first_ten_cubes = [value**3 for value in range(1,11)]

for cube in first_ten_cubes:
    print(cube)
'''


    
        