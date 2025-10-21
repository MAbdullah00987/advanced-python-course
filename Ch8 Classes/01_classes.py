

#Object-oriented programming (OOP) is one of the most effective approaches to writing
#software. In object-oriented programming, you write classes that represent real-world things
#and situations, and you create objects based on these classes. When you write a class, you define
#the general behavior that a whole category of objects can have.

#Making an object from a class is called instantiation, and you work with instances of a class. In this 
#chapter you’ll write classes and create instances of those classes.


#Creating and Using a Class

#You can model almost anything using classes. Let’s start by writing a simple
#class, Dog, that represents a dog—not one dog in particular, but any dog. What
#do we know about most pet dogs? Well, they all have a name and an age. We
#also know that most dogs sit and roll over. Those two pieces of information
#(name and age) and those two behaviors (sit and roll over) will go in our Dog
#class because they’re common to most dogs. This class will tell Python how
#to make an object representing a dog. After our class is written, we’ll use it to
#make individual instances, each of which represents one specific dog.

#Creating the Dog Class

'''
#Each instance created from the Dog class will store a name and an age, and
#we’ll give each dog the ability to sit() and roll_over():

# Define a class named Dog. A class is a blueprint for creating objects.
class Dog:
    """A simple attempt to model a dog."""  # This is a docstring that describes what the class does.

    # The __init__ method is a special method that runs automatically when a new Dog object is created.
    def __init__(self, name, age):
        """Initialize name and age attributes."""  # This docstring explains what the method does.
        
        # 'self.name' creates an attribute named 'name' for the specific dog object being created.
        # The value of 'name' is assigned from the argument passed to the method.
        self.name = name
        
        # 'self.age' creates an attribute named 'age' for the dog object.
        # The value of 'age' is assigned from the argument passed to the method.
        self.age = age

    # Define a method named 'sit' that belongs to the Dog class.
    def sit(self):
        """Simulate a dog sitting in response to a command."""  # Docstring describing what the method does.
        
        # Print a message showing that this specific dog is sitting.
        # 'self.name' refers to the dog's name for this instance.
        print(f"{self.name} is now sitting.")

    # Define another method named 'roll_over' for the Dog class.
    def roll_over(self):
        """Simulate rolling over in response to a command."""  # Docstring describing what the method does.
        
        # Print a message showing that this specific dog has rolled over.
        print(f"{self.name} rolled over!")
        
        '''
        
#Making an Instance from a Class
        
#Think of a class as a set of instructions for how to make an instance. The
#Dog class is a set of instructions that tells Python how to make individual
#instances representing specific dogs.
'''
# Define a class named Dog. This is the same Dog class as before.
class Dog:
    """A simple attempt to model a dog."""  # Docstring describing the class.

    # The __init__ method initializes new Dog objects with given attributes.
    def __init__(self, name, age):
        """Initialize name and age attributes."""
        self.name = name  # Assign the 'name' argument to the 'name' attribute of the Dog instance.
        self.age = age    # Assign the 'age' argument to the 'age' attribute of the Dog instance.

    # Define a method 'sit' to simulate the dog sitting.
    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name} is now sitting.")  # Prints a message showing what the dog is doing.

    # Define a method 'roll_over' to simulate the dog rolling over.
    def roll_over(self):
        """Simulate rolling over in response to a command."""
        print(f"{self.name} rolled over!")  # Prints a message for the roll over action.


# --- Object Creation and Usage Section ---

# Create an instance (object) of the Dog class named 'my_dog'.
# We pass two arguments: the dog's name ('Willie') and age (6).
my_dog = Dog('Willie', 6)

# Print the dog's name using the 'name' attribute of the 'my_dog' object.
print(f"My dog's name is {my_dog.name}.")

# Print the dog's age using the 'age' attribute of the 'my_dog' object.
print(f"My dog is {my_dog.age} years old.")

# Call the 'sit()' method to simulate the dog sitting.
my_dog.sit()

# Call the 'roll_over()' method to simulate the dog rolling over.
my_dog.roll_over()
'''

#Accessing Attributes

#To access the attributes of an instance, you use dot notation. We access the
#value of my_dog’s attribute name 2 by writing:
#my_dog.name

#Dot notation is used often in Python. This syntax demonstrates how
#Python finds an attribute’s value. Here, Python looks at the instance my_dog
#and then finds the attribute name associated with my_dog. This is the same
#attribute referred to as self.name in the class Dog. We use the same approach
#to work with the attribute age 3.
#The output is a summary of what we know about my_dog:
#My dog's name is Willie.
#My dog is 6 years old.


#Calling Methods
'''
class Dog:
 --snip--
my_dog = Dog('Willie', 6)
my_dog.sit()
my_dog.roll_over()
'''

#To call a method, give the name of the instance (in this case, my_dog)
#and the method you want to call, separated by a dot. When Python reads
#my_dog.sit(), it looks for the method sit() in the class Dog and runs that
#code. Python interprets the line my_dog.roll_over() in the same way.

#Creating Multiple Instances

'''
# 7-7. Infinity (NOTE: This file has been repurposed to hold the Dog Class code)
# This comment explains the overall purpose of the code block below.

# --- Class Definition ---
class Dog:
    """A simple attempt to model a dog."""

    # Define the constructor method, which runs when a new Dog object is created.
    # 'self' is a reference to the instance itself; 'name' and 'age' are parameters.
    def __init__(self, name, age):
        """Initialize name and age attributes."""
        # Assign the 'name' parameter value to the instance's attribute 'self.name'.
        self.name = name
        # Assign the 'age' parameter value to the instance's attribute 'self.age'.
        self.age = age

    # Define a method (a function that belongs to the class) called 'sit'.
    # It takes 'self' as its only required argument.
    def sit(self):
        """Simulate a dog sitting in response to a command."""
        # Print a message using an f-string to access the dog's name attribute.
        print(f"{self.name.title()} is now sitting.")

    # Define a method called 'roll_over'.
    def roll_over(self):
        """Simulate rolling over in response to a command."""
        # Print a message using the dog's name, capitalized.
        print(f"{self.name.title()} rolled over!")

# --- Creating Instances and Calling Methods ---

# Create the first instance of the Dog class, passing 'Willie' and 6 to __init__.
my_dog = Dog('Willie', 6)
# Create the second instance of the Dog class, passing 'Lucy' and 3 to __init__.
your_dog = Dog('Lucy', 3)

# Interact with the first dog instance (my_dog)
# Print the 'name' attribute of 'my_dog', capitalized.
print(f"My dog's name is {my_dog.name.title()}.")
# Print the 'age' attribute of 'my_dog'.
print(f"My dog is {my_dog.age} years old.")
# Call the 'sit' method on the 'my_dog' instance.
my_dog.sit()
# Call the 'roll_over' method on the 'my_dog' instance.
my_dog.roll_over()

# Interact with the second dog instance (your_dog)
# Print a newline for separation, then print the name attribute of 'your_dog'.
print(f"\nYour dog's name is {your_dog.name.title()}.")
# Print the 'age' attribute of 'your_dog'.
print(f"Your dog is {your_dog.age} years old.")
# Call the 'sit' method on the 'your_dog' instance.
your_dog.sit()
# Call the 'roll_over' method on the 'your_dog' instance.
your_dog.roll_over()

# Note: The original infinite loop code was replaced to fix the user's class error.
   '''
   
   
#Working with Classes and Instances

#You can use classes to represent many real-world situations. Once you write
#a class, you’ll spend most of your time working with instances created from
#that class. One of the first tasks you’ll want to do is modify the attributes
#associated with a particular instance. You can modify the attributes of an
#instance directly or write methods that update attributes in specific ways.

#The Car Class

#Let’s write a new class representing a car. Our class will store information
#about the kind of car we’re working with, and it will have a method that
#summarizes this information:

'''
class Car:
    """A simple attempt to represent a car."""
    
    def __init__(self, make,model,year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        
    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    
my_new_car = Car('BMW M3','sedan',2024)
print(my_new_car.get_descriptive_name())

#To make the class more interesting, let’s add an attribute that changes
#over time. We’ll add an attribute that stores the car’s overall mileage.

#Setting a Default Value for an Attribute

#When an instance is created, attributes can be defined without being
#passed in as parameters. These attributes can be defined in the __init__()
#method, where they are assigned a default value.
#Let’s add an attribute called odometer_reading that always starts with a
#value of 0. We’ll also add a method read_odometer() that helps us read each
#car’s odometer:
   
'''
'''
# Define a class named Car
class Car:
  #  """A simple attempt to represent a car."""  # Docstring describing the purpose of the class

    # Initialize attributes to describe a car
    def __init__(self, make, model, year):
      #  """Initialize attributes to describe a car."""
        self.make = make                 # Store the car's manufacturer
        self.model = model               # Store the car's model name
        self.year = year                 # Store the car's manufacturing year
        self.odometer_reading = 0        # Initialize the odometer reading to 0 by default

    # Define a method to get a neatly formatted descriptive name
    def get_descriptive_name(self):
       # """Return a neatly formatted descriptive name."""
        full_name = f"{self.year} {self.make} {self.model}"  # Combine year, make, and model
        return full_name.title()  # Return the formatted string with title case

    # Define a method to read and display the car's current mileage
    def read_odometer(self):
        #"""Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")  # Display odometer reading


# --- Create an instance (object) of the Car class ---
my_new_car = Car('audi', 'a4', 2024)  # Create a Car object with make, model, and year

# --- Use the object's methods ---
print(my_new_car.get_descriptive_name())  # Print the car's full descriptive name
my_new_car.read_odometer()                # Print the car's current odometer reading

'''

#Modifying Attribute Values

#You can change an attribute’s value in three ways: you can change the value
#directly through an instance, set the value through a method, or increment
#the value (add a certain amount to it) through a method. Let’s look at each
#of these approaches.

#Modifying an Attribute’s Value Directly

#The simplest way to modify the value of an attribute is to access the attribute directly through an
# instance. Here we set the odometer reading to 23 directly:

'''
class Car:
 ''''''
my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_new_car.odometer_reading = 23
my_new_car.read_odometer()

#Modifying an Attribute’s Value Through a Method
'''

'''
class Car:
 #--snip--
 def update_odometer(self, mileage):
  """Set the odometer reading to the given value."""
  self.odometer_reading = mileage
my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_new_car.update_odometer(23)
my_new_car.read_odometer()

'''

#We can extend the method update_odometer() to do additional work every
#time the odometer reading is modified. Let’s add a little logic to make sure
#no one tries to roll back the odometer reading:

'''
class Car:

  def update_odometer(self, mileage):
 
 #Set the odometer reading to the given value.
 #Reject the change if it attempts to roll the odometer back.
 
   if mileage >= self.odometer_reading:
    self.odometer_reading = mileage
   else:
    print("You can't roll back an odometer!")
    
   ''' 
    #Now update_odometer() checks that the new reading makes sense before
#modifying the attribute. If the value provided for mileage is greater than
#or equal to the existing mileage, self.odometer_reading, you can update
#the odometer reading to the new mileage 1. If the new mileage is less
#than the existing mileage, you’ll get a warning that you can’t roll back an
#odometer.

#Incrementing an Attribute’s Value Through a Method

#Say we buy a used car and put 100 miles on it between the time we buy it and the time we register it.
#Here a method that allows us to pass this incremental amount and add that value to the odometer reading:

'''
class Car:
# --snip--
 def update_odometer(self, mileage):
  """Set the odometer reading to the given value.
  Reject the change if it attempts to roll the odometer back."""
  if mileage >= self.odometer_reading:
   self.odometer_reading = mileage
  else:
   print("You can't roll back an odometer!")
 def increment_odometer(self, miles):
 #"""Add the given amount to the odometer reading."""
  self.odometer_reading += miles
my_used_car = Car('subaru', 'outback', 2019)
print(my_used_car.get_descriptive_name())
my_used_car.update_odometer(23_500)
my_used_car.read_odometer()
my_used_car.increment_odometer(100)
my_used_car.read_odometer()
'''

# Important Note:
#You can use methods like this to control how users of your program update values
#such as an odometer reading, but anyone with access to the program can set the odometer reading to any
#value by accessing the attribute directly. Effective security takes
#extreme attention to detail in addition to basic checks like those shown here.

#Inheritance

#You don’t always have to start from scratch when writing a class. If the class
#you’re writing is a specialized version of another class you wrote, you can
#use inheritance. When one class inherits from another, it takes on the attributes and methods of the 
#first class. The original class is called the parent
#class, and the new class is the child class. The child class can inherit any
#or all of the attributes and methods of its parent class, but it’s also free to
#define new attributes and methods of its own.


#The __init__() Method for a Child Class

'''
class Car:
    #A simple attempt to represent a car."
    def __init__(self, make, model, year):
 #Initialize attributes to describe a car.
     self.make = make
     self.model = model
     self.year = year
     self.odometer_reading = 0
    def get_descriptive_name(self):
    #"""Return a neatly formatted descriptive name."""
     long_name = f"{self.year} {self.make} {self.model}"
     return long_name.title()
    def read_odometer(self):
    #"""Print a statement showing the car's mileage."""
     print(f"This car has {self.odometer_reading} miles on it.")
    def update_odometer(self, mileage):
     #"""Set the odometer reading to the given value."""
     if mileage >= self.odometer_reading:
      self.odometer_reading = mileage
     else:
      print("You can't roll back an odometer!")
    def increment_odometer(self, miles):
     #"""Add the given amount to the odometer reading."""
        self.odometer_reading += miles
    class ElectricCar(Car):
    #"""Represent aspects of a car, specific to electric vehicles."""
     def __init__(self, make, model, year):
    #"""Initialize attributes of the parent class."""
      super().__init__(make, model, year)
    my_leaf = ElectricCar('nissan', 'leaf', 2024)
    print(my_leaf.get_descriptive_name())
'''

'''
class Car:
 
 class ElectricCar(Car):
 #"""Represent aspects of a car, specific to electric vehicles."""
  def __init__(self, make, model, year):
 
 #Initialize attributes of the parent class.
 #Then initialize attributes specific to an electric car.
 
   super().__init__(make, model, year)
   self.battery_size = 40
 def describe_battery(self):
 #"""Print a statement describing the battery size."""
  print(f"This car has a {self.battery_size}-kWh battery.")
 my_leaf = ElectricCar('nissan', 'leaf', 2024)
 print(my_leaf.get_descriptive_name())
 my_leaf.describe_battery()
 '''
 
 #Instances as Attributes
 
 #When modeling something from the real world in code, you may find that
#you’re adding more and more detail to a class. You’ll find that you have a
#growing list of attributes and methods and that your files are becoming
#lengthy. In these situations, you might recognize that part of one class can
#be written as a separate class. You can break your large class into smaller
#classes that work together; this approach is called composition.

# Define a parent class called Car
'''
class Car:
    """A simple attempt to represent a generic car."""  # Docstring describing what the class represents

    # Initialize attributes for make, model, and year
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make      # Store the car's manufacturer name
        self.model = model    # Store the car's model name
        self.year = year      # Store the car's production year

    # Define a method to return a descriptive name for the car
    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        full_name = f"{self.year} {self.make} {self.model}"  # Combine year, make, and model into one string
        return full_name.title()  # Return the name in title case (e.g., "2024 Nissan Leaf")


# Define a class called Battery that models a battery for an electric car
class Battery:
    """A simple attempt to model a battery for an electric car."""  # Docstring explaining the purpose

    def __init__(self, battery_size=40):
        """Initialize the battery's attributes with a default value."""
        self.battery_size = battery_size  # Store the battery size in kilowatt-hours (kWh)

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")  # Display the battery capacity


# Define a subclass (child class) ElectricCar that inherits from Car
class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""  # Docstring for ElectricCar class

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class (Car),
        then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)  # Call the parent class's __init__() method
        self.battery = Battery()  # Create a new instance of Battery as an attribute of ElectricCar


# --- Create an instance (object) of ElectricCar ---
my_leaf = ElectricCar('nissan', 'leaf', 2024)  # Create an electric car object

# --- Display car information ---
print(my_leaf.get_descriptive_name())  # Print the car's descriptive name (from parent class Car)

# --- Display battery information ---
my_leaf.battery.describe_battery()  # Call the describe_battery() method from the Battery class

'''
#Modeling Real-World Objects
'''
As you begin to model more complicated things like electric cars, you’ll
wrestle with interesting questions. Is the range of an electric car a property
of the battery or of the car? If we’re only describing one car, it’s probably
fine to maintain the association of the method get_range() with the Battery
class. But if we’re describing a manufacturer’s entire line of cars, we probably want to move get_range() to the ElectricCar class. The get_range() method
would still check the battery size before determining the range, but it would
report a range specific to the kind of car it’s associated with. Alternatively,
we could maintain the association of the get_range() method with the battery but pass it a parameter such as car_model. The get_range() method would
then report a range based on the battery size and car model.
This brings you to an interesting point in your growth as a programmer. When you wrestle with questions like these, you’re thinking at a higher
Classes   173
logical level rather than a syntax-focused level. You’re thinking not about
Python, but about how to represent the real world in code. When you reach
this point, you’ll realize there are often no right or wrong approaches to
modeling real-world situations. Some approaches are more efficient than
others, but it takes practice to find the most efficient representations. If
your code is working as you want it to, you’re doing well! Don’t be discouraged if you find you’re ripping apart your classes and rewriting them several
times using different approaches. In the quest to write accurate, efficient
code, everyone goes through this process.
'''

#Importing Classes

#As you add more functionality to your classes, your files can get long, even
#when you use inheritance and composition properly. In keeping with the
#overall philosophy of Python, you’ll want to keep your files as uncluttered as
#possible. To help, Python lets you store classes in modules and then import
#the classes you need into your main program.

'''
# Define a class named Car to represent a car.
class Car:
    """A simple attempt to represent a car."""  # Docstring describing the purpose of this class.

    # Define the constructor method (__init__) to initialize object attributes.
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make                # Store the manufacturer name (e.g., 'Toyota')
        self.model = model              # Store the car model (e.g., 'Corolla')
        self.year = year                # Store the manufacturing year (e.g., 2024)
        self.odometer_reading = 0       # Initialize the odometer (mileage) to 0 by default.

    # Define a method that returns a neatly formatted name of the car.
    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"  # Combine year, make, and model.
        return long_name.title()                             # Return the formatted name.

    # Define a method to display the current odometer reading.
    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")  # Display mileage info.

    # Define a method to update the odometer to a specific mileage.
    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:       # Ensure new mileage is not less than current mileage.
            self.odometer_reading = mileage        # Update the odometer value.
        else:
            print("You can't roll back an odometer!")  # Warn if someone tries to set a lower mileage.

    # Define a method to increase the odometer reading by a certain amount.
    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles  # Add miles to the current odometer reading.


# --- Create and test an instance of the Car class ---

# Create a Car object with make, model, and year.
my_new_car = Car('audi', 'a4', 2024)

# Print the full descriptive name of the car using the method.
print(my_new_car.get_descriptive_name())

# Display the initial odometer readi
'''

#Storing Multiple Classes in a Module
'''
# Define a parent class called Car
class Car:
    """A simple attempt to represent a general car."""  # Docstring explaining what this class does.

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make      # Store the car's manufacturer (e.g., 'Tesla', 'Nissan')
        self.model = model    # Store the car's model (e.g., 'Model 3', 'Leaf')
        self.year = year      # Store the car's manufacturing year (e.g., 2024)

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name for the car."""
        long_name = f"{self.year} {self.make} {self.model}"  # Combine year, make, and model
        return long_name.title()                             # Return formatted name


# Define a separate class named Battery (composition relationship with ElectricCar)
class Battery:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=40):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size  # Store the battery size in kWh (default: 40 kWh)

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.batter
'''

#Importing Multiple Classes from a Module

#You can import as many classes as you need into a program file. If we
#want to make a regular car and an electric car in the same file, we need to
#import both classes, Car and ElectricCar:
#my_cars.py 1 from car import Car, ElectricCar
#2 my_mustang = Car('ford', 'mustang', 2024)
#print(my_mustang.get_descriptive_name())
#3 my_leaf = ElectricCar('nissan', 'leaf', 2024)
#print(my_leaf.get_descriptive_name())

#Importing an Entire Module

#Using Aliases
'''
As you saw in Chapter 8, aliases can be quite helpful when using modules
to organize your projects’ code. You can use aliases when importing classes
as well.
As an example, consider a program where you want to make a bunch
of electric cars. It might get tedious to type (and read) ElectricCar over and
over again. You can give ElectricCar an alias in the import statement:
from electric_car import ElectricCar as EC
Now you can use this alias whenever you want to make an electric car:
my_leaf = EC('nissan', 'leaf', 2024)
Classes   179
You can also give a module an alias. Here’s how to import the entire
electric_car module using an alias:
import electric_car as ec
Now you can use this module alias with the full class name:
my_leaf = ec.ElectricCar('nissan', 'leaf', 2024)
'''

#Finding Your Own Workflow

