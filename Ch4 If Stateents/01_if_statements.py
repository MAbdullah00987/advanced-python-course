

#A Simple Example

'''
cars = ['audi','subaru','bmw','porsche','mclaren']

for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())
    
    
    food_i_like = ['Pizza', 'Salad','Dumplings','Tacos','Biryani']
    
    for food in food_i_like:
        print(food.upper())
    else:
        print(food.title())
    '''
    
#Conditional Tests
#At the heart of every if statement is an expression that can be evaluated as
#True or False and is called a conditional test.

#Ignoring Case When Checking for Equality
'''
digit = 1
digit == 2

print(digit)
print(digit)
'''

#Checking for Inequality

'''
requested_topping = 'mushrooms'
if requested_topping != 'anchovies':
 print("Hold the anchovies!")
'''

#Numerical Comparisons
'''
answer = 17
if answer != 42:
 print("That is not the correct answer. Please try again!")
'''

#Checking Multiple Conditions

#Using and to Check Multiple Conditions

#Using or to Check Multiple Conditions

#Checking Whether a Value Is in a List

#Checking Whether a Value Is Not in a List
        
#Boolean Expressions      
 
 #if statements
 
# When you understand conditional tests, you can start writing if statements.
#Several different kinds of if statements exist, and your choice of which to
#use depends on the number of conditions you need to test. You saw several
#examples of if statements in the discussion about conditional tests, but now
#let’s dig deeper into the topic.

#Simple if Statements
'''
age = 19
if age >= 18:
    print("if you are old enough to vote")
    print("have you registerrd to vote yet?")
'''
#if-else Statements
'''
age = 17
if age >= 18:
    print("you are old enough to vote")
    print("Have you registered to vote yet")
else:
    print("Sorry, you sre too young too vote")
    print("Please register to vote as soon as you tuen 18")
    
   # If the conditional test 1 passes, the first block of indented print()
#calls is executed. If the test evaluates to False, the else block 2 is executed.
#Because age is less than 18 this time, the conditional test fails and the code
#in the else block is executed:
'''
#The if-elif-else Chain

'''
age = 19
if age < 4:
    print("Your admission cost is 0 dollar")
elif age < 15:
    print("Your admission cost is 20 dollar")
elif age < 18:
    print("Your admission cost is 25 dollar")
else:
    print("Your admission cosrt is 40 dollar")
    
'''
# Using Multiple elif Blocks
''''
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
elif age < 70:
    price = 50
else :
    price = 20
print(f"Your admission cost is ${price}.")
   
#Omitting the else Block

#Python does not require an else block at the end of an if-elif chain.
#Sometimes, an else block is useful. Other times, it’s clearer to use an additional
#elif statement that catches the specific condition of interest:

ticket_price = 200

if ticket_price > 600:
    print (f"You can visit with canada with this {ticket_price}.")
elif ticket_price > 300:
    print(f"oyu can visit italy with this {ticket_price}.")
elif ticket_price > 250:
    print(f"You can visit norway with this {ticket_price}.")
else:
    print(f"you can visit england with this {ticket_price}.")
    '''
    
#Testing Multiple Conditions
'''
requested_toppings = ['mushrooms','extra cheese']

if 'mushrooms' in requested_toppings:
 print("Adding mushrooms")
 if 'pepproni' in requested_toppings:
    print("Adding pepproni")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese")
         
print("Finished making your pizza")
'''
'''
requested_toppings = ['mushrooms', 'extra cheese']
if 'mushrooms' in requested_toppings:
 print("Adding mushrooms.")
elif 'pepperoni' in requested_toppings:
 print("Adding pepperoni.")
elif 'extra cheese' in requested_toppings:
 print("Adding extra cheese.")
print("\nFinished making your pizza!")
    '''
    
    #Using if Statements with Lists
    #You can do some interesting work when you combine lists and if statements.
#You can watch for special values that need to be treated differently than
#other values in the list. You can efficiently manage changing conditions,
#such as the availability of certain items in a restaurant throughout a shift.
#You can also begin to prove that your code works as you expect it to in all
#possible situations.

'''
requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']
for requested_topping in requested_toppings:
 print(f"Adding {requested_topping}.")
print("\nFinished making your pizza!")
    
    '''
    
#Checking That a List Is Not Empty
   
'''
requested_toppings = []
if requested_toppings:
 for requested_topping in requested_toppings:
  print(f"Adding {requested_topping}.")
  print("\nFinished making your pizza!")
else:
 print("Are you sure you want a plain pizza?")
 '''
 
#Using Multiple Lists

'''
available_toppings = ['mushrooms', 'olives', 'green peppers',
 'pepperoni', 'pineapple', 'extra cheese']
requested_toppings = ['mushrooms', 'french fries', 'extra cheese']
for requested_topping in requested_toppings:
  if requested_topping in available_toppings:
   print(f"Adding {requested_topping}.")
else:
 print(f"Sorry, we don't have {requested_topping}.")
 print("\nFinished making your pizza!")
 '''
 
 
 