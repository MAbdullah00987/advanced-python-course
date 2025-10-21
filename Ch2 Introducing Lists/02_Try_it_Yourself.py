

#------------------------------------TRY IT YOURSELF----------------------------------------------
#Try these short programs to get some firsthand experience with Python’s lists.
#You might want to create a new folder for each chapter’s exercises, to keep
#them organized.
#---------------------------------------#2-1.-----------------------------------------------------
# Names: Store the names of a few of your friends in a list called names. Print
#each person’s name by accessing each element in the list, one at a time.
#Solution of 2.1

'''
#chootiye_friends = ['Subhan','Sheikh','Chita','Jahaz']
#message_chootiye_friends = f"One of my past ex Chootiye friends are : {chootiye_friends[0],chootiye_friends[2],chootiye_friends[3],chootiye_friends[1]}."
#print(message_chootiye_friends)
'''


#----------------------------------------2-2.-------------------------------------------------------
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

#----------------------------------------2-3.-------------------------------------------------------
#Your Own List: Think of your favorite mode of transportation, such as a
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

#--------------------------This note is part of 2.4------------------------------------------------
#The following exercises are a bit more complex than those in Chapter 2, but
#they give you an opportunity to use lists in all of the ways described.
#-----------------------------------------3-4.-----------------------------------------------------
# Guest List: If you could invite anyone, living or deceased, to dinner, who
#would you invite? Make a list that includes at least three people you’d like to
#invite to dinner. Then use your list to print a message to each person, inviting
#them to dinner.
#(continued)

'''
#First Method Using Append list 
# This example uses the append() method to add items to a list.
# The list stores names of guests to invite to dinner.

Guests_list = []  # Create an empty list to store guest names.
Guests_list.append('Hanzallah')  # Add 'Hanzallah' to the end of the list using append().
Guests_list.append('Z.Ansari')   # Add 'z.Ansari' to the end of the list using append().
Guests_list.append('Mustafa')    # Add 'Mustafa' to the end of the list using append().
Guests_list.append('Zaib')       # Add 'Zaib' to the end of the list using append().
Guests_list.append('Abdullah')   # Add 'Abdullah' to the end of the list using append().

# Print an invitation message for each guest by accessing their name using the index.
print(f"Hey {Guests_list[0]} Hey [Name], join me for dinner this Friday—you must come!\n.")
print(f"Hey {Guests_list[1]} Hey [Name], join me for dinner this Friday—you must come!\n.")
print(f"Hey {Guests_list[2]} Hey [Name], join me for dinner this Friday—you must come!\n.")
print(f"Hey {Guests_list[3]} Hey [Name], join me for dinner this Friday—you must come!\n.")
print(f"Hey {Guests_list[4]} Hey [Name], join me for dinner this Friday—you must come!\n.")


#Second Method using index list
# Create a list of guest names
guests = ['Hanzallah', 'Z.Ansari', 'Mustafa', 'Zaib', 'Abdullah']  

# Print invitation for the first guest
print(f"Dear {guests[0].title()}, I would be honoured if you join me for dinner")  
# Print invitation for the second guest
print(f"Dear {guests[1].title()}, I would be honoured if you join me for dinner") 
# Print invitation for the third guest
print(f"Dear {guests[2].title()}, I would be honoured if you join me for dinner")
# Print invitation for the fourth guest
print(f"Dear {guests[3].title()}, I would be honoured if you join me for dinner")
# Print invitation for the fifth guest
print(f"Dear {guests[4].title()}, I would be honoured if you join me for dinner")  
'''

#-----------------------------------------2-5. -------------------------------------------------
# Changing Guest List: You just heard that one of your guests can’t make the
#dinner, so you need to send out a new set of invitations. You’ll have to think of
##someone else to invite.
#• Start with your program from Exercise 3-4. Add a print() call at the end of
#your program, stating the name of the guest who can’t make it.
#• Modify your list, replacing the name of the guest who can’t make it with the
#name of the new person you are inviting.
#• Print a second set of invitation messages, one for each person who is still in
#your list.

#First Method Using Append list 
# This example uses the append() method to add items to a list.
# The list stores names of guests to invite to dinner.
'''
message_1 = "--------------------------------Guests List---------------------------------------- "
Guests_list = []  # Create an empty list to store guest names.
Guests_list.append('Hanzallah')  # Add 'Hanzallah' to the end of the list using append().
Guests_list.append('Z.Ansari')   # Add 'z.Ansari' to the end of the list using append().
Guests_list.append('Mustafa')    # Add 'Mustafa' to the end of the list using append().
Guests_list.append('Zaib')       # Add 'Zaib' to the end of the list using append().
Guests_list.append('Abdullah')   # Add 'Abdullah' to the end of the list using append().

# Print an invitation message for each guest by accessing their name using the index.
print(message_1)
print(f"Hey {Guests_list[0]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[1]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[2]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[3]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[4]} \n Join me for dinner this Today—you must come!.")

#Start with your program from Exercise 3-4. Add a print() call at the end of
#your program, stating the name of the guest who can’t make it.

print(f"Hey {Guests_list[2]} , You are invited to dinner tonight—why can’t you make it?.")
print(f"Hey {Guests_list[4]} , You are invited to dinner tonight—why can’t you make it?.")

#Modify your list, replacing the name of the guest who can’t make it with the
#name of the new person you are inviting.

message_2 = "--------------------------Modify Guests List-------------------------------------"
Modify_Guests_list = []
Modify_Guests_list.append('Alamdar')
Modify_Guests_list.append('Imran')

print(f"Hey {Modify_Guests_list[0]}, Your seat is saved for tonight’s dinner—come join us!.")
print(f"Hey {Modify_Guests_list[1]}, Your seat is saved for tonight’s dinner—come join us!.")

#Print a second set of invitation messages, one for each person who is still in
#your list

print(message_2)
print(f"-----New invitations-----")
print(f"Hey {Guests_list[0]}, Dinner is ready—Come join us!.")
print(f"Hey {Guests_list[1]}, Dinner is ready-Come join us!.")
print(f"Hey {Guests_list[3]}, Dinner is ready—Come join us!.")
print(f"Hey {Modify_Guests_list[0]}, Dinner is ready—come join us!.")
print(f"Hey {Modify_Guests_list[1]}, Dinner is ready—come join us!.")

'''
#----------------------------------------2-6. -------------------------------------------------
# More Guests: You just found a bigger dinner table, so now more space is
#available. Think of three more guests to invite to dinner.
#• Start with your program from Exercise 3-4 or 3-5. Add a print() call to the
#end of your program, informing people that you found a bigger table.
#• Use insert() to add one new guest to the beginning of your list.
##• Use insert() to add one new guest to the middle of your list.
#• Use append() to add one new guest to the end of your list.
#• Print a new set of invitation messages, one for each person in your list.

'''
message_1 = "--------------------------------Guests List---------------------------------------- "
Guests_list = []  # Create an empty list to store guest names.
Guests_list.append('Hanzallah')  # Add 'Hanzallah' to the end of the list using append().
Guests_list.append('Z.Ansari')   # Add 'z.Ansari' to the end of the list using append().
Guests_list.append('Mustafa')    # Add 'Mustafa' to the end of the list using append().
Guests_list.append('Zaib')       # Add 'Zaib' to the end of the list using append().
Guests_list.append('Abdullah')   # Add 'Abdullah' to the end of the list using append().


# Print an invitation message for each guest by accessing their name using the index.
print(message_1)
print(f"Hey {Guests_list[0]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[1]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[2]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[3]} \n Join me for dinner this Today—you must come!.")
print(f"Hey {Guests_list[4]} \n Join me for dinner this Today—you must come!.")

#Start with your program from Exercise 3-4. Add a print() call at the end of
#your program, stating the name of the guest who can’t make it.

print(f"Hey {Guests_list[2]} , You are invited to dinner tonight—why can’t you make it?.")
print(f"Hey {Guests_list[4]} , You are invited to dinner tonight—why can’t you make it?.")

#Modify your list, replacing the name of the guest who can’t make it with the
#name of the new person you are inviting.

message_2 = "--------------------------Modify Guests List-------------------------------------"
Modify_Guests_list = []
Modify_Guests_list.append('Alamdar')
Modify_Guests_list.append('Imran')

print(f"Hey {Modify_Guests_list[0]}, Your seat is saved for tonight’s dinner—come join us!.")
print(f"Hey {Modify_Guests_list[1]}, Your seat is saved for tonight’s dinner—come join us!.")

#Print a second set of invitation messages, one for each person who is still in
#your list

print(message_2)
print(f"-----New invitations-----")
print(f"Hey {Guests_list[0]}, Dinner is ready—Come join us!.")
print(f"Hey {Guests_list[1]}, Dinner is ready-Come join us!.")
print(f"Hey {Guests_list[3]}, Dinner is ready—Come join us!.")
print(f"Hey {Modify_Guests_list[0]}, Dinner is ready—come join us!.")
print(f"Hey {Modify_Guests_list[1]}, Dinner is ready—come join us!.")


message_3 = "---------------Invite More Guests---------------------------"
print(message_3)

#Start with your program from Exercise 3-4 or 3-5. Add a print() call to the
#end of your program, informing people that you found a bigger table.

print("\nSending out new invitations for bigger table.")

print(f"Hey {Guests_list[0]}, You are invited to dinner.")
print(f"Hey {Guests_list[1]}, You are invited to dinner.")
print(f"Hey {Guests_list[3]}, You are invited to dinner.")
print(f"Hey {Modify_Guests_list[0]}, You are invited to dinner.")
print(f"Hey {Modify_Guests_list[1]}, You are invited to dinner.")

#Use insert() to add one new guest to the beginning of your list.
Guests_list.append('Sameer')
Guests_list.insert(0,'Sameer')

#Use insert() to add one new guest to the middle of your list.
Guests_list.append('Hussain')
Guests_list.insert(3,'Hussain')


#• Use append() to add one new guest to the end of your list.
Modify_Guests_list.append('Khuzaifa')
Modify_Guests_list.insert(1,'Khuzaifa')


#• Print a new set of invitation messages, one for each person in your list
print(f"Hey {Guests_list[0]}, You are invited to dinner.")
print(f"Hey {Guests_list[3]}, You are invited to dinner.")
print(f"Hey {Modify_Guests_list[1]}, You are invited to dinner.")

'''


#----------------------------------------2-7.-------------------------------------------------------
# Shrinking Guest List: You just found out that your new dinner table won’t
#arrive in time for the dinner, and now you have space for only two guests.
#• Start with your program from Exercise 3-6. Add a new line that prints a
#message saying that you can invite only two people for dinner.
#• Use pop() to remove guests from your list one at a time until only two
#names remain in your list. Each time you pop a name from your list, print a
#message to that person letting them know you’re sorry you can’t invite them
#to dinner.
#• Print a message to each of the two people still on your list, letting them
#know they’re still invited.
##• Use del to remove the last two names from your list, so you have an empty
#list. Print your list to make sure you actually have an empty list at the end of
#your program.
#-----------------------------------------------------------------------------------------------

# Shrinking Guest List: You just found out that your new dinner table won’t
#arrive in time for the dinner, and now you have space for only two guests.
#• Start with your program from Exercise 3-6. Add a new line that prints a
#message saying that you can invite only two people for dinner.

'''

Guests_list = ['Sameer', 'Hanzallah', 'Z.Ansari', 'Hussain', 'Mustafa', 'Zaib', 'Abdullah', 'Sameer']
Modify_Guests_list = ['Alamdar', 'Khuzaifa', 'Imran', 'Khuzaifa']

#ou just found out that your new dinner table won’t
#arrive in time for the dinner, and now you have space for only two guests.

print(f"Bad News for Everyone! The new dinner wont arrive in table ,So i only have space for two guests")

#Remove guests using pop()

remove_guest_1 = Guests_list.pop()
print(f"Im so sorry , {remove_guest_1}, but i cant invite you to dinner. I trust you will understand my situation.")

remove_guest_2 = Guests_list.pop()
print(f"I'm so sorry, {remove_guest_2}, but I can't invite you to dinner. I trust you will understand my situation.")

remove_guest_3 = Guests_list.pop()
print(f"I'm so sorry, {remove_guest_3}, but I can't invite you to dinner. I trust you will understand my stuation.")


remove_guest_4 = Guests_list.pop()
print(f"I'm so sorry, {remove_guest_4}, but I can't invite you to dinner. I trust you will understand my situation.")

remove_guest_5 = Guests_list.pop()
print(f"I'm so sorry, {remove_guest_5}, but I can't invite you to dinner. I trust you will understand my situation")

remove_guest_6 = Guests_list.pop()
print(f"I'm so sorry, {remove_guest_6}, but I can't invite you to dinner. i trust you will understand my situation.")

remove_guest_7 = Guests_list.pop()
print(f"I'm so sorry, {remove_guest_7}, but I can't invite you to dinner. I trust you will understand my  situation")



# Print message to the two guests still invited
Guests_list_2 = []
Guests_list_2.append('Sameer')
Guests_list_2.append('Abdullah')
print(f"Hey {Guests_list_2[0] } , You are invited to dinner.")
print(f"Hey {Guests_list_2[1] } , You are invited to dinner.")

# Remove all guests from the lists safely
Guests_list.clear()
Modify_Guests_list.clear()

# Print the empty lists to confirm they are empty
print("\nOur final guest lists are empty now:")
print(Guests_list)
print(Modify_Guests_list)

'''

#------------------------------------------2-8.------------------------------------------------------
#Seeing the World: Think of at least five places in the world you’d like
#to visit.
#• Store the locations in a list. Make sure the list is not in alphabetical order.
#• Print your list in its original order. Don’t worry about printing the list neatly;
#just print it as a raw Python list.
#• Use sorted() to print your list in alphabetical order without modifying the
#actual list.
#• Show that your list is still in its original order by printing it.
#• Use sorted() to print your list in reverse-alphabetical order without changing the order of the original list.
##• Show that your list is still in its original order by printing it again.
#• Use reverse() to change the order of your list. Print the list to show that its
#order has changed.
#• Use reverse() to change the order of your list again. Print the list to show
#it’s back to its original order.
#• Use sort() to change your list so it’s stored in alphabetical order. Print the
#list to show that its order has been changed.
#• Use sort() to change your list so it’s stored in reverse-alphabetical order.
#Print the list to show that its order has changed.

#Seeing the World: Think of at least five places in the world you’d like
#to visit.
# Norrway
# Finland
# Germany 
# Italy
# Japan

#• Store the locations in a list. Make sure the list is not in alphabetical order.
Places_Love_to_visit = ['Norway','Finland','Germany','Italy','Japan']

'''
#• Print your list in its original order. Don’t worry about printing the list neatly;
#just print it as a raw Python list.
print(Places_Love_to_visit)

#• Use sorted() to print your list in alphabetical order without modifying the
#actual list.

Places_Love_to_visit.sort()
print(Places_Love_to_visit)

#• Show that your list is still in its original order by printing it.
Places_Love_to_visit = ['Norway','Finland','Germany','Italy','Japan']
print(Places_Love_to_visit)

#Use sorted() to print your list in reverse-alphabetical order without changing the order of the
#original list

Places_Love_to_visit.sort(reverse=True)
print(Places_Love_to_visit)

#Show that your list is still in its original order by printing it again

Places_Love_to_visit = ['Norway','Finland','Germany','Italy','Japan']
print(Places_Love_to_visit)

#Use reverse() to change the order of your list. Print the list to show that its
#order has changed

Places_Love_to_visit.sort(reverse=True)
print(Places_Love_to_visit.sort())

#Use reverse() to change the order of your list again. Print the list to show
#it’s back to its original order.

Places_Love_to_visit.sort(reverse=True)
print(Places_Love_to_visit)

#Use sort() to change your list so it’s stored in alphabetical order. Print the
#list to show that its order has been changed.

print(Places_Love_to_visit)
Places_Love_to_visit.sort()
print(Places_Love_to_visit)

#Use sort() to change your list so it’s stored in reverse-alphabetical order.
#Print the list to show that its order has changed.

print(Places_Love_to_visit)
Places_Love_to_visit.sort()
print(Places_Love_to_visit)


#Solve With ai match mistakes 

#Store the locations in a list. Make sure the list is not in alphabetical order.
places_to_visit = ['Norway', 'Finland','Germany','Italy','Pakistan']

#Print your list in its original order. Don’t worry about printing the list neatly;
#just print it as a raw Python list.

print(f"Original order: {places_to_visit}.")

#Use sorted() to print your list in alphabetical order without modifying the
#actual list.

places_to_visit.sort()
print(f"Alphabetical Order Sorted :",sorted(places_to_visit))

#Show that your list is still in its original order by printing it.

print(f"Original order confirmed: {places_to_visit}")

#Use sorted() to print your list in reverse-alphabetical order without changing the order of the 
# original list.

places_to_visit.sort(reverse=True)
print(f"Reverse Alphahabetical order : {places_to_visit}." )

#Show that your list is still in its original order by printing it again

print(f"List is original order again: {places_to_visit}.")

#Use reverse() to change the order of your list. Print the list to show that its
#order has changed.
places_to_visit.sort(reverse=True)
print(f"The list of order has changed : {places_to_visit} ")

#Use reverse() to change the order of your list again. Print the list to show
#it’s back to its original order.

places_to_visit.sort(reverse=True)
print(f"print the llist to show its back to original order : {places_to_visit}." )

#Use sort() to change your list so it’s stored in alphabetical order. Print the
#list to show that its order has been changed.

places_to_visit.sort()
print(f"The order of list has changed :", places_to_visit)

#Use sort() to change your list so it’s stored in reverse-alphabetical order.
#Print the list to show that its order has changed.

places_to_visit.sort(reverse=True)
print(f"Print the list to show that the order has changed :" ,places_to_visit)

'''
#----------------------------------------------2-9-------------------------------------------------- 
#Dinner Guests: Working with one of the programs from Exercises 3-4
#through 3-7 (pages 41–42), use len() to print a message indicating the number
#of people you’re inviting to dinner.

'''
# Start with the guest list from a previous exercise
guests = ["Albert Einstein", "Marie Curie", "Nikola Tesla", "Isaac Newton", "Leonardo da Vinci", "Ada Lovelace"]

# Use len() to find the number of guests
number_of_guests = len(guests)

# Print a message stating the number of people invited
print(f"I am inviting {number_of_guests} people to dinner.")

'''

dinner_guests = ['ali','Umar','aby','anny','andy']

#Next, to find out how many people are in the list, we'll use the len() function.
#This function returns the number of items in a list (or any other iterable object).

number_of_guests = len(dinner_guests)
#Finally, we'll use a print statement to display the result in a clear, friendly message

print(f'I am inviting {number_of_guests} people to dinner.')

#Putting it all together, the complete program looks like this:

# A list of dinner guests
dinner_guests = ['Albert Einstein', 'Marie Curie', 'Leonardo da Vinci']

# Use the len() function to find the number of guests
number_of_guests = len(dinner_guests)

# Print a message indicating the number of people invited to dinner
print(f'I am inviting {number_of_guests} people to dinner.')




#---------------------------------------------2-10--------------------------------------------------
# #Every Function: Think of things you could store in a list. For example, you
#could make a list of mountains, rivers, countries, cities, languages, or anything
#else you’d like. Write a program that creates a list containing these items and
#then uses each function introduced in this chapter at least once

# A list of countries to visit, not in alphabetical order.

countries = ["Japan", "Brazil", "New Zealand", "Egypt", "Iceland"]
print(f"Original list: {countries}")

# ----------------- Accessing and Modifying Elements -----------------

# Accessing an element by its index.
print(f"I want to visit {countries[0]}.")

# Modifying an element by its index.
countries[1] = "United States"
print(f"Modified list after changing one country: {countries}")


# ----------------- Adding Elements -----------------

# Use append() to add a new country to the end of the list.
countries.append("China")
print(f"List after using append(): {countries}")

# Use insert() to add a new country to the beginning of the list.
countries.insert(0, "Germany")
print(f"List after using insert(): {countries}")


# ----------------- Removing Elements -----------------

# Use del to remove a country by its position.
del countries[2]
print(f"List after using del to remove an item by index: {countries}")

# Use pop() to remove the last country from the list and use it.
popped_country = countries.pop()
print(f"List after using pop(): {countries}")
print(f"The country I will not visit is {popped_country}.")

# Use remove() to remove a country by its value.
if "United States" in countries:
    countries.remove("United States")
    print(f"List after using remove() to remove 'United States': {countries}")
else:
    print("'United States' is not in the list, so it cannot be removed.")


# ----------------- Sorting and Reversing -----------------

# Use sorted() for a temporary alphabetical sort. The original list is unchanged.
print(f"Sorted alphabetically (temporary): {sorted(countries)}")
print(f"Original list is still unchanged: {countries}")

# Use sorted() for a temporary reverse-alphabetical sort.
print(f"Sorted reverse-alphabetically (temporary): {sorted(countries, reverse=True)}")

# Use sort() to permanently sort the list alphabetically.
countries.sort()
print(f"List after permanent sort(): {countries}")

# Use reverse() to permanently reverse the order of the list.
countries.reverse()
print(f"List after permanent reverse(): {countries}")


# ----------------- Finding Length -----------------

# Use len() to find the number of items in the list.
number_of_countries = len(countries)
print(f"There are now {number_of_countries} countries in my list.")



#-----------------------------------------2-11. ------------------------------------------------
#Intentional Error: If you haven’t received an index error in one of your programs yet,
# try to make one happen. Change an index in one of your programs
##to produce an index error. Make sure you correct the error before closing the
#program.

'''
# A list with three items
names = ['Alice', 'Bob', 'Charlie']

# This line will intentionally cause an IndexError because index 3 is out of range
print(names[3])

#A list with 5 names

names_list = ['aby','andi','abby','andy','jeniffer']

print (names_list[6])

'''
#-------------------------------------------Summary------------------------------------------------
#In this chapter, you learned what lists are and how to work with the individual items in a list.
# You learned how to define a list and how to add and
#how to avoid index errors when you’re working with lists.
#In Chapter 4 you’ll learn how to work with items in a list more efficiently.
#By looping through each item in a list using just a few lines of code you’ll be
#able to work efficiently, even when your list contains thousands or millions
#of items.





