
'''
message = "Hello Python World!"
start ="Python Crash Course"

print(message)
print(start)


first_name = "Muhammad"
Last_name = "Abdullah"
full_name = f"{first_name} {Last_name}"
print(full_name)




first_name = "Muhammad"
last_name = "Abdullah"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")


first_letter = "First Letter of a program"
Second_letter = "Last letter of a paragraph"

Complete_letter = f"{first_letter} {Second_letter}"

print(f"Starting THIS Crash Course Today!, {Complete_letter.title()}!")


First_part = "Starting NEW Example"
Second_part = "Ending These examplees"

Full_part = f"{First_part} {Second_part}"

print(f"Start " ,Full_part.title() , "Today!")



#2-1. Simple Message: Assign a message to a variable, and then print that message.

message = "Hey There! This is my new program"

print(message)




#2-2. Simple Messages: Assign a message to a variable, and print that message.
#Then change the value of the variable to a new message, and print the new message.

message = "Hey There! This is my new program"
print(message)

message = "i want to master python "
print(message)



#complex_list = ["John Doe", 30, True, 175.5, ["Python", "JavaScript"]]
#print(complex_list)

list_example = "apple", 123, 456.678, False ,"Banana"

list_example2 = "apple", 123, 456.678, False ,"Banana"

list_example3 = "apple", 123, 456.678, False ,"Banana"

print(list_example)
print(list_example2)
print(list_example3)        
'''
'''

#2. Storing Key-Value Pairs in a Dictionary

user_profile = {
    "username": "coder_23",
    "id": 101,
    "is_active": True,
    "last_login": "2025-05-20",
    "preferences": {"theme": "dark", "notifications": True}
}
print(user_profile)

my_profile = {
    "username": "endingknott00987",
    "id": 145 ,
    "is_active": True,
    "Last_Login": "2025-08-17",
    "prefeerences": {"theme": "light", "notifications": False}
    
}

for key, value in my_profile.items():
    print(f"{key}: {value}")
    
    '''
    
    
    
#3. Using a deque for Efficient Appending and Popping

#A deque (double-ended queue) from the collections module is a specialized list-like 
#container that provides O(1) time complexity for appending and popping elements from both 
#ends. This is more efficient than a standard list for certain operations.
    
'''
from collections import deque

log_history = deque(maxlen=5)
log_history.append("User logged in")
log_history.append("File uploaded")
log_history.append("Data processed")
log_history.append("Report generated")
log_history.append("User logged out")
log_history.append("Error detected") # This will automatically remove "User logged in"
#print(log_history)


for entry in log_history:
    print(entry)
    


from collections import deque

data_history = deque(maxlen=7)
data_history.append("Session started")
data_history.append("Configuration loaded")
data_history.append("Connection established")
data_history.append("Data received")
data_history.append("Data processed")
data_history.append("Response sent")

data_history.append("Session ended") # This will automatically remove "Session started"

for entry in data_history:
    print(entry)



from collections import deque

data_learning = deque(maxlen=7)

data_learning.append("Session Started")
data_learning.append("Configuration Loaded")
data_learning.append("Connection Established")
data_learning.append("Data Received")
data_learning.append("Data Processed")
data_learning.append("Response Sent")
data_learning.append("Session Ended") 

for entry in data_learning:
    print(entry)
    
    '''
    
    #4. Storing a Function as a Variable
    

#In Python, functions are first-class objects, meaning they can be assigned to
#variables, passed as arguments, and returned from other functions.

'''
def multiply(x, y):
     return x * y

my_function = multiply
result = my_function(5, 4)
print(f"Result of the function call: {result}")


def divide(a,b):
    return a/b

my_functions = divide;
result = my_functions(56,67)
print(f"Result of the function call: {result}")



def addition(a,b):
    return a + b
my_functions = addition;
result = my_functions(67,78)
print(f"Result of the function call: {result}")

 '''
 
 #5. Storing Multiple Values in a NamedTuple

#A namedtuple from the collections module provides a way to create a tuple
#where elements can be accessed by name, not just by index. This makes the
#code more readable and self-documenting.

#in python a fuction is defined usind def keyword
'''
from collections import namedtuple

Point = namedtuple("Point", ["x", "y", "z"])
point_3d = Point(x=10, y=20, z=30)
print(f"X coordinate: {point_3d.x}")
print(f"Y coordinate: {point_3d.y}")
print(f"Z coordinate: {point_3d.z}")



from collections import definedtuple

Point = definedtuple("Point", ["a","b","c"])
point_3d = Point(a = 13,b = 14,c = 15)

print(f"A coordinate: {point_3d.a}")
print(f"B coordinate: {point_3d.b}")
print(f"C coordinate: {point_3d.c}")



#6. Storing a Class Instance (Object) 

#1. The Class Definition
class Car:
#2. The Constructor Method
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False
#3. The Method Definition
    def start_engine(self):
        self.is_running = True
        print(f"The {self.year} {self.make} {self.model} engine is now running.")
#4. Creating an Object
my_car = Car(make="Tesla", model="Model 3", year=2023)
#5. Accessing Attributes and Calling Methods
print(f"Car object stored: {my_car.make} {my_car.model}")
my_car.start_engine()


     
  
class Bike:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False
        
    def start_engine(self):
        self.is_running = True
        print(f"The {self.year} {self.brand} {self.model} engine is now running.")

my_Bike = Bike(brand="Honda", model="CBR500R", year=2022)
print(f"Bike object stored: {my_Bike.brand} {my_Bike.model}")
my_Bike.start_engine()   
        
        
'''

'''
#7. Storing a Lambda Function
#A lambda function is a small, anonymous function defined with the lambda keyword. 
#It's often used for simple, one-off operations.

add_five = lambda x: x + 5
result = add_five(10)
print(f"Result of lambda function: {result}")


add_ten = lambda y : y + 10
result = add_ten(20)
print(f"Result of lambda function: {result:}")



#add_ten = lambda y: y + 10
#result = add_ten(20)
'''


'''
#9. Storing a Regular Expression Object

#A regular expression object, compiled using the re.compile() function,
#is a pre-compiled pattern for matching strings. Storing it in a variable is more
#efficient if the pattern is used multiple times.

import re

email_pattern = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
test_email = "test@example.com"
is_valid = email_pattern.match(test_email)

if is_valid:
    print(f"'{test_email}' is a valid email address.")
else:
    print(f"'{test_email}' is not a valid email address.")
    
    
    import re
    email_pattern = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-Za-Z0-9.-]+\.[a-zA-Z]{2,}#")
    test_email = "test@example.com"
    is_valid = email_pattern.match(test_email)
    if is_valid:
        print(f"'{test_email}' is a valid email address.")
    else:
        print(f"'{test_email}' is not a valid email address.")
        
    '''
   # 10. Storing a Coroutine
#A coroutine is a special type of generator that can be paused and resumed. 
#They are fundamental to asynchronous programming in Python.


'''
import asyncio

async def fetch_data(url):
    print(f"Fetching data from {url}...")
    await asyncio.sleep(1) # Simulate network delay
    print("Data fetched!")
    return {"status": "ok", "url": url}

async def main():
    task = fetch_data("https://api.example.com/data")
    print(f"Coroutine object stored in variable: {task}")
    result = await task
    print(f"Result from coroutine: {result}")

if __name__ == "__main__":
    asyncio.run(main())
#The task variable holds the coroutine object itself, which can be passed around and 
#awaited later to get its final result. This is a core concept in the asyncio library.
'''



import asyncio

async def fetch_data(url):
    print(f"Fetching data from {url}...")
    await asyncio.sleep(1) # Simulate network delay
    print("Data fetched!")
    return {"status": "ok", "url": url}

async def main():
    task = fetch_data("https://api.example.com/data")
    print(f"Coroutine object stored in variable: {task}")
    result = await task
    print(f"Result from coroutine: {result}")
    
    