#----------------------------------------TRY IT YOURSELF-----------------------------------------------



#-----------------------------------------------9-1.----------------------------------------------------
# Restaurant: Make a class called Restaurant. The __init__() method for
#Restaurant should store two attributes: a restaurant_name and a cuisine_type.
#Make a method called describe_restaurant() that prints these two pieces of
#information, and a method called open_restaurant() that prints a message indicating that the restaurant 
# is open.
#Make an instance called restaurant from your class. Print the two attributes individually, and then
# call both methods.
#---------------------------------------------------------------------------------------------------

'''
    # Define a class named Restaurant to represent a restaurant
class Restaurant:
    """A simple attempt to model a restaurant."""  # Docstring describing the purpose of the class

    # The __init__ method initializes the class attributes when a new Restaurant object is created
    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant_name and cuisine_type attributes."""
        self.restaurant_name = restaurant_name   # Store the restaurant's name in an instance variable
        self.cuisine_type = cuisine_type         # Store the type of cuisine offered in an instance variable

    # Define a method to describe the restaurant
    def describe_restaurant(self):
        """Print a description of the restaurant."""
        print(f"Restaurant Name: {self.restaurant_name}")  # Print the restaurant's name
        print(f"It serves {self.cuisine_type} cuisine.")   # Print the type of cuisine the restaurant offers

    # Define a method to simulate opening the restaurant
    def open_restaurant(self):
        """Print a message indicating that the restaurant is open."""
        print(f"{self.restaurant_name} is now open for business!")  # Display a message indicating it's open


# --- Create an instance (object) of the Restaurant class below this line ---

# Create an instance of Restaurant named 'restaurant' with name and cuisine type
restaurant = Restaurant('The Spice House', 'Pakistani')

# Print the restaurant name directly using the attribute
print(f"Restaurant Name: {restaurant.restaurant_name}")

# Print the cuisine type directly using the attribute
print(f"Cuisine Type: {restaurant.cuisine_type}")

# Call the describe_restaurant() method to display restaurant details
restaurant.describe_restaurant()

# Call the open_restaurant() method to show that the restaurant is open
restaurant.open_restaurant()

'''
#-----------------------------------------------9-2.---------------------------------------------------
# Three Restaurants: Start with your class from Exercise 9-1. Create three
#different instances from the class, and call describe_restaurant() for each
#instance.
#---------------------------------------------------------------------------------------------------
'''
# Define a class named Restaurant
class Restaurant:
    """A simple attempt to model a restaurant."""  # A short description of what this class does.

    # Initialize the attributes (restaurant_name and cuisine_type)
    def __init__(self, restaurant_name, cuisine_type):
        """Initialize the restaurant_name and cuisine_type attributes."""
        self.restaurant_name = restaurant_name   # Store the restaurant's name in an instance variable.
        self.cuisine_type = cuisine_type         # Store the type of cuisine the restaurant offers.

    # Define a method to describe the restaurant
    def describe_restaurant(self):
        """Print a description of the restaurant."""
        # Print out the restaurant's name
        print(f"Restaurant Name: {self.restaurant_name}")
        # Print out the cuisine type, and add a new line for cleaner output
        print(f"Cuisine Type: {self.cuisine_type}\n")

    # Define a method to show that the restaurant is open
    def open_restaurant(self):
        """Print a message indicating that the restaurant is open."""
        # Print a message showing that this restaurant is open for business
        print(f"{self.restaurant_name} is now open for business!")


# --- Create three different instances (objects) of the Restaurant class ---

# Create the first restaurant instance with name and cuisine type
restaurant1 = Restaurant('The Spice House', 'Pakistani')

# Create the second restaurant instance with name and cuisine type
restaurant2 = Restaurant('Sushi World', 'Japanese')

# Create the third restaurant instance with name and cuisine type
restaurant3 = Restaurant('Pasta Palace', 'Italian')

# Print a header message before displaying details of the restaurants
print("Here are the details of our restaurants:\n")

# Call the describe_restaurant() method for each restaurant object
restaurant1.describe_restaurant()  # Displays details of The Spice House
restaurant2.describe_restaurant()  # Displays details of Sushi World
restaurant3.describe_restaurant()  # Displays details of Pasta Palace
'''

#-----------------------------------------------9-3.---------------------------------------------------
# Users: Make a class called User. Create two attributes called first_name
#and last_name, and then create several other attributes that are typically stored
#in a user profile. Make a method called describe_user() that prints a summary
#of the user’s information. Make another method called greet_user() that prints
#a personalized greeting to the user.
#Create several instances representing different users, and call both methods for each user.
#---------------------------------------------------------------------------------------------------
'''
# Define a class named User to represent a user's basic profile
class User:
    """A simple class to store information about a user."""  # Docstring describing what the class does
    
    # Define the initializer method to set up user attributes
    def __init__(self, first_name, last_name, age, email, location):
        """Initialize the user's first name, last name, age, email, and location."""
        self.first_name = first_name  # Store user's first name
        self.last_name = last_name    # Store user's last name
        self.age = age                # Store user's age
        self.email = email            # Store user's email address
        self.location = location      # Store user's location (e.g., city or country)
        
    # Define a method to display a summary of the user's profile
    def describe_user(self):
        """Print a summary of the user's profile information."""
        print(f"User Profile Summary:\n")  # Header for the profile summary
        print(f"First Name: {self.first_name}")   # Print first name
        print(f"Last Name: {self.last_name}")     # Print last name
        print(f"Age: {self.age}")                 # Print age
        print(f"Email: {self.email}")             # Print email
        print(f"Location: {self.location}\n")     # Print location and add a newline for spacing
        
    # Define a method to greet the user personally
    def greet_user(self):
        """Print a personalized greeting for the user."""
        print(f"Hello, {self.first_name.title()} {self.last_name.title()}! Welcome back!\n")  # Greeting message


# --- Create instances (objects) of the User class and call methods ---

# Create the first user instance with user details
user1 = User('John', 'Doe', 28, 'JohnDoe@gmail.com', 'New York')  # Integer used for age for consistency
user1.describe_user()  # Display user's profile summary
user1.greet_user()     # Display personalized greeting


# Create the second user instance
user2 = User('Jane', 'Smith', 24, 'JaneSmith@gmail.com', 'California')
user2.describe_user()
user2.greet_user()


# Create the third user instance
user3 = User('Emily', 'Davis', 30, 'EmilyDavis@gmail.com', 'Texas')
user3.describe_user()
user3.greet_user()
    
    
        '''
        
#-----------------------------------------------9-4.---------------------------------------------------
#Number Served: Start with your program from Exercise 9-1 (page 162).
#Add an attribute called number_served with a default value of 0. Create an
#instance called restaurant from this class. Print the number of customers the
#restaurant has served, and then change this value and print it again.

#Add a method called set_number_served() that lets you set the number of
#customers that have been served. Call this method with a new number and print
#the value again.
#Add a method called increment_number_served() that lets you increment
#the number of customers who’ve been served. Call this method with any number
#you like that could represent how many customers were served in, say, a day of
#business.
#------------------------------------------------------------------------------------------------------
'''
class Restaurant:  # Corrected class name spelling

    def __init__(self, restaurant_name, cuisine_type):  # Constructor method to initialize attributes
        self.restaurant_name = restaurant_name  # Store the restaurant's name
        self.cuisine_type = cuisine_type        # Store the cuisine type (corrected typo)
        self.number_served = 0                  # Initialize number served to 0

    def describe_restaurant(self):  # Method to describe the restaurant
        # Print the restaurant’s name and the type of cuisine it offers.
        print(f"Restaurant Name : {self.restaurant_name}")  # Print the restaurant's name
        print(f"Cuisine Type: {self.cuisine_type}")         # Print the cuisine type

    def open_restaurant(self):  # Method to announce the restaurant is open
        # Print a message indicating that the restaurant is open.
        print(f"{self.restaurant_name} is now open for business!")  # Print open message

    def set_number_served(self, number):  # Setter method to update number served
        # Set the number of customers served to a specific value.
        if number >= 0:  # Number should be non-negative
            self.number_served = number  # Update number_served attribute
        else:
            print("Number of customers served cannot be negative.")  # Error if negative

    def increment_number_served(self, additional_customers):  # Method to increase customers served
        # Add the given number to the total number of customers served.
        if additional_customers >= 0:  # Ensure the increment is non-negative
            self.number_served += additional_customers  # Increment number_served
        else:
            print("Additional customers cannot be negative.")  # Error for negative increment


# Create an instance of Restaurant with given name and cuisine type
restaurant = Restaurant("The Spice House", "Pakistani")

restaurant.describe_restaurant()  # Call the describe_restaurant method to show details
restaurant.open_restaurant()      # Call open_restaurant to announce it is open

print(f"Customers served : {restaurant.number_served}")  # Show initial customers served (0)

restaurant.number_served = 25  # Directly update number_served attribute to 25
print(f"Updated customers served : {restaurant.number_served}")  # Print updated number served

restaurant.set_number_served(50)  # Use setter method to update number served to 50
print(f"After using set_number_served() {restaurant.number_served}")  # Print current number served

restaurant.increment_number_served(30)  # Increment customers served by 30
print(f"After using increment_number_served() {restaurant.number_served}")  # Print updated total

'''


#------------------------------------------------9-5.---------------------------------------------------
#Login Attempts: Add an attribute called login_attempts to your User class
#from Exercise 9-3 (page 162). Write a method called increment_login_attempts()
#that increments the value of login_attempts by 1. Write another method called
#reset_login_attempts() that resets the value of login_attempts to 0.
#Make an instance of the User class and call increment_login_attempts()
#several times. Print the value of login_attempts to make sure it was incremented
#properly, and then call reset_login_attempts(). Print login_attempts again to
#make sure it was reset to 0
#-----------------------------------------------------------------------------------------------------
    
'''
class User:
    #A simple attempt to model a user profile.
    
     # Initialize the class with user attributes
     
     def __init__(self, first_name, last_name, age, email, location):
          #Initialize user attributes like name, age, email, and location.
          self.first_name = first_name
          self.last_name = last_name
          self.age= age
          self.email=email
          self.location=location
          self.login_attempts=0
      # Define a method to describe the user
      
     def describe_user(self):
    #Print a summary of the user's information.
        print("User Profile Summary:\n") 
        print(f"First Name: {self.first_name}")
        print(f"Last Name: {self.last_name}")  
        print(f"Age: {self.age}")               
        print(f"Email: {self.email}")          
        print(f"Location: {self.location}\n")    
        print(f"Login Attempts: {self.login_attempts}\n")
          
      # Define a method to greet the user
     def greet_user(self):
         #Print a personalized greeting to the user.
         print(f"Hello,{self.first_name.title()} {self.last_name.title()}! Welcome Back!\n")
         
         # Define a method to increment login attempts by 1
     def increment_login_attempts(self):
          self.login_attempts += 1 
        # Define a method to reset login attempts back to 0
          
     def reset_login_attempts(self):
         
         self.login_attempts = 0
         
          
    # --- Create a user instance ---
user1 = User('John', 'Doe', 28, 'JohnDoe@gmail.com', 'New York') 

user1.describe_user() 
user1.greet_user()

    
# --- Simulate multiple login attempts ---
print("Simulating multiple login attempts...\n")
user1.increment_login_attempts()  # First attempt
user1.increment_login_attempts()  # Second attempt
user1.increment_login_attempts()  # Third attempt

# --- Display the number of login attempts ---
print(f"Login attempts after 3 tries: {user1.login_attempts}\n")  # Should show 3

# --- Reset login attempts ---
print("Resetting login attempts...\n")
user1.reset_login_attempts()  # Reset the count to 0

# --- Display the value again to confirm it reset properly ---
print(f"Login attempts after reset: {user1.login_attempts}\n")  # Should show 0
             
'''

#----------------------------------------------9-6.-------------------------------------------------- 
# Ice Cream Stand: An ice cream stand is a specific kind of restaurant. Write
#a class called IceCreamStand that inherits from the Restaurant class you wrote in
#Exercise 9-1 (page 162) or Exercise 9-4 (page 166). Either version of the class
#will work; just pick the one you like better. Add an attribute called flavors that
#stores a list of ice cream flavors. Write a method that displays these flavors.
#Create an instance of IceCreamStand, and call this method.
#------------------------------------------------------------------------------------------------------
'''
# Define a class named Restaurant
class Restaurant:
    """A simple attempt to model a restaurant."""  # A docstring describing what this class represents
    
    # The constructor method that runs automatically when a new object is created
    def __init__(self, restaurant_name, cuisine_type):
        """Initialize name and cuisine type attributes."""  # Describe what this function does
        self.restaurant_name = restaurant_name  # Store the restaurant's name
        self.cuisine_type = cuisine_type        # Store the type of cuisine
        self.number_served = 0                  # Initialize number of customers served to 0 (default value)

    # Define a method that describes the restaurant
    def describe_restaurant(self):
        """Print a description of the restaurant."""  # Describe what this function does
        print(f"Restaurant Name: {self.restaurant_name}")  # Print the restaurant's name
        print(f"Cuisine Type: {self.cuisine_type}")        # Print the cuisine type

    # Define a method that shows the restaurant is open
    def open_restaurant(self):
        """Print a message indicating that the restaurant is open."""  # Describe what this function does
        print(f"{self.restaurant_name} is now open for business!")  # Print a message showing the restaurant is open


# Define a subclass called IceCreamStand that inherits from Restaurant
class IceCreamStand(Restaurant):
    """Represent an ice cream stand, which is a specific type of restaurant."""  # A docstring explaining this subclass

    # Constructor for the child class (inherits from Restaurant)
    def __init__(self, restaurant_name, cuisine_type, flavors):
        """
        Initialize attributes of the parent class,
        and then initialize attributes specific to an ice cream stand.
        """
        super().__init__(restaurant_name, cuisine_type)  # Call the parent class constructor
        self.flavors = flavors  # Store a list of available ice cream flavors specific to this stand

    # Define a method to display all available flavors
    def display_flavors(self):
        """Display the available ice cream flavors."""  # Describe what this method does
        print(f"\nWelcome to {self.restaurant_name}! Here are the available flavors:")  # Print a welcome header
        for flavor in self.flavors:  # Loop through each flavor in the list
            print(f"- {flavor}")  # Print each flavor on a new line


# --- Create an instance of the IceCreamStand class ---
ice_cream_stand = IceCreamStand(
    "Frosty Delights",          # Name of the ice cream stand
    "Desserts",                 # Type of cuisine
    ["Vanilla", "Chocolate", "Strawberry", "Mint", "Cookies & Cream"]  # List of available flavors
)

# --- Call the methods to display information about the ice cream stand ---
ice_cream_stand.describe_restaurant()  # Call inherited method to show restaurant name and cuisine type
ice_cream_stand.display_flavors()      # Call subclass method to display available ice cream flavors

'''

#-----------------------------------------------9-7.--------------------------------------------------
# Admin: An administrator is a special kind of user. Write a class called
#Admin that inherits from the User class you wrote in Exercise 9-3 (page 162)
#or Exercise 9-5 (page 167). Add an attribute, privileges, that stores a list of
#strings like "can add post", "can delete post", "can ban user", and so on.
#Write a method called show_privileges() that lists the administrator’s set of
#privileges. Create an instance of Admin, and call your method.
#----------------------------------------------------------------------------------------------------
'''
# Define a parent class called User
class User:
    """A simple attempt to represent a user profile."""  # A docstring explaining the purpose of this class

    # The constructor method initializes user attributes when an instance is created
    def __init__(self, first_name, last_name, age, email, location):
        """Initialize user attributes."""  # A short description of what this method does
        self.first_name = first_name   # Store the user's first name
        self.last_name = last_name     # Store the user's last name
        self.age = age                 # Store the user's age
        self.email = email             # Store the user's email address
        self.location = location       # Store the user's location

    # Define a method to display user information
    def describe_user(self):
        """Print a summary of the user's information."""  # Describe what this method does
        print(f"\nUser Profile Summary:")  # Print a header line
        print(f"First Name: {self.first_name}")  # Display user's first name
        print(f"Last Name: {self.last_name}")    # Display user's last name
        print(f"Age: {self.age}")                # Display user's age
        print(f"Email: {self.email}")            # Display user's email
        print(f"Location: {self.location}")      # Display user's location

    # Define a method to greet the user personally
    def greet_user(self):
        """Print a personalized greeting to the user."""  # Explain what this method does
        print(f"\nHello, {self.first_name.title()} {self.last_name.title()}! Welcome back!")  # Print a greeting message


# Define a subclass called Admin that inherits from User
class Admin(User):
    """Represent an admin user with special privileges."""  # A docstring describing this subclass

    # The constructor initializes attributes from the parent and adds new ones for admin
    def __init__(self, first_name, last_name, age, email, location):
        """Initialize attributes of the parent class, then add privileges for the admin."""  # Explain constructor
        super().__init__(first_name, last_name, age, email, location)  # Call the parent class constructor
        # Define a list of admin privileges (specific to Admin class)
        self.privileges = [
            "can add post",
            "can delete post",
            "can ban user",
            "can modify user settings",
            "can reset passwords"
        ]

    # Define a method to display the admin's privileges
    def show_privileges(self):
        """Display the list of privileges available to the admin."""  # Explain what this method does
        print(f"\nAdmin Privileges for {self.first_name.title()} {self.last_name.title()}:")  # Header line
        for privilege in self.privileges:  # Loop through each privilege in the list
            print(f"- {privilege}")  # Print each privilege on a separate line


# --- Create an instance of the Admin class ---
admin_user = Admin("Alice", "Johnson", 30, "alice.admin@example.com", "New York")  # Create an Admin object

# --- Call methods to display information ---
admin_user.describe_user()    # Display general user info (inherited from User)
admin_user.greet_user()       # Greet the user (inherited from User)
admin_user.show_privileges()  # Display special admin privileges (unique to Admin)

 '''


#-----------------------------------------------9-8.----------------------------------------------------
# Privileges: Write a separate Privileges class. The class should have one
#attribute, privileges, that stores a list of strings as described in Exercise 9-7.
#Move the show_privileges() method to this class. Make a Privileges instance
#as an attribute in the Admin class. Create a new instance of Admin and use your
#method to show its privileges.
#-------------------------------------------------------------------------------------------------------
'''
# Define a parent class called User
class User:
    """A simple attempt to represent a user profile."""  # Docstring describing the purpose of this class

    def __init__(self, first_name, last_name, age, email, location):
        """Initialize attributes to describe a user."""  # Constructor method to initialize user info
        self.first_name = first_name   # Store the user's first name
        self.last_name = last_name     # Store the user's last name
        self.age = age                 # Store the user's age
        self.email = email             # Store the user's email address
        self.location = location       # Store the user's location

    def describe_user(self):
        """Print a summary of the user's information."""  # Method to describe user info
        print(f"\nUser Profile Summary:")  # Print header
        print(f"First Name: {self.first_name}")  # Print first name
        print(f"Last Name: {self.last_name}")    # Print last name
        print(f"Age: {self.age}")                # Print age
        print(f"Email: {self.email}")            # Print email
        print(f"Location: {self.location}")      # Print location

    def greet_user(self):
        """Print a personalized greeting to the user."""  # Method to greet user
        print(f"\nHello, {self.first_name.title()} {self.last_name.title()}! Welcome back!")  # Print greeting


# Define a new class called Privileges
class Privileges:
    """A class to store and show privileges of an Admin user."""  # Docstring describing the purpose

    def __init__(self, privileges=None):
        """Initialize the privileges attribute."""  # Constructor for Privileges
        # Use a default list of privileges if none are provided
        if privileges is None:
            self.privileges = [
                "can add post",
                "can delete post",
                "can ban user",
                "can modify settings"
            ]
        else:
            self.privileges = privileges  # Use provided list

    def show_privileges(self):
        """Display the list of privileges."""  # Method to print privileges
        print("\nAdmin Privileges:")  # Header line
        if self.privileges:  # Check if privileges exist
            for privilege in self.privileges:  # Loop through the list
                print(f"- {privilege}")  # Print each privilege
        else:
            print("- This user has no privileges assigned.")  # Message if list is empty


# Define a subclass Admin that inherits from User
class Admin(User):
    """Represent an admin user with special privileges."""  # Docstring describing Admin class

    def __init__(self, first_name, last_name, age, email, location):
        """Initialize attributes of the parent class, then add a Privileges instance."""  # Explain constructor
        super().__init__(first_name, last_name, age, email, location)  # Call User class constructor
        # Create a Privileges object and assign it as an attribute of Admin
        self.privileges = Privileges()  


# --- Create an instance of the Admin class ---
admin_user = Admin("Alice", "Johnson", 30, "alice.admin@example.com", "New York")  # Create Admin object

# --- Call the inherited methods from User ---
admin_user.describe_user()  # Describe admin (inherited)
admin_user.greet_user()     # Greet the admin (inherited)

# --- Call the show_privileges() method from the Privileges class ---
admin_user.privileges.show_privileges()  # Access Privileges object and call its method

'''

#-----------------------------------------------9-9.----------------------------------------------------
# Battery Upgrade: Use the final version of electric_car.py from this section.
#Add a method to the Battery class called upgrade_battery(). This method
#should check the battery size and set the capacity to 65 if it isn’t already. Make
#an electric car with a default battery size, call get_range() once, and then
#call get_range() a second time after upgrading the battery. You should see an
#increase in the car’s range.
#--------------------------------------------------------------------------------------------------------

'''
# Define the parent class 'Car'
class Car:
    """A simple attempt to represent a car."""  # Docstring describing what this class does

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""  # Constructor method for Car
        self.make = make       # Store the manufacturer of the car
        self.model = model     # Store the car model
        self.year = year       # Store the manufacturing year
        self.odometer_reading = 0  # Set a default value for odometer reading (starts at 0)

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""  # Method to return full car name
        full_name = f"{self.year} {self.make} {self.model}"  # Combine year, make, and model
        return full_name.title()  # Return the formatted name

    def read_odometer(self):
        """Print a statement showing the car’s mileage."""  # Method to show car mileage
        print(f"This car has {self.odometer_reading} miles on it.")  # Display odometer value


# Define the Battery class, which will be used by ElectricCar (composition)
class Battery:
    """A simple attempt to model a battery for an electric car."""  # Docstring describing the class

    def __init__(self, battery_size=40):
        """Initialize the battery’s attributes."""  # Constructor for Battery
        self.battery_size = battery_size  # Store battery size, default is 40 kWh

    def describe_battery(self):
        """Print a statement describing the battery size."""  # Method to display battery info
        print(f"This car has a {self.battery_size}-kWh battery.")  # Display battery capacity

    def get_range(self):
        """Print a statement about the range this battery provides."""  # Method to estimate driving range
        # Determine range based on battery size
        if self.battery_size == 40:
            range_estimate = 150  # Approximate range in miles for a 40 kWh battery
        elif self.battery_size == 65:
            range_estimate = 225  # Approximate range in miles for a 65 kWh battery

        # Display the estimated range
        print(f"This car can go about {range_estimate} miles on a full charge.")

    def upgrade_battery(self):
        """Check the battery size and upgrade it to 65 kWh if not already upgraded."""  # Method to upgrade battery
        if self.battery_size < 65:  # Check if battery size is less than 65
            self.battery_size = 65  # Upgrade to 65 kWh
            print("\nBattery upgraded to 65-kWh!")  # Notify the user about the upgrade
        else:
            print("\nBattery is already upgraded!")  # Message if battery is already at 65 kWh


# Define the ElectricCar class, which inherits from Car
class ElectricCar(Car):
    """Represent aspects of a car specific to electric vehicles."""  # Docstring describing the subclass

    def __init__(self, make, model, year):
        """Initialize attributes of the parent class, then attributes specific to an electric car."""  # Constructor
        super().__init__(make, model, year)  # Call the parent class initializer
        self.battery = Battery()  # Create a Battery instance as an attribute (composition)


# --- Create an instance of ElectricCar and demonstrate the battery upgrade feature ---

# Create an electric car with a default 40-kWh battery
my_electric_car = ElectricCar('nissan', 'leaf', 2024)

# Print the full descriptive name of the car
print(my_electric_car.get_descriptive_name())

# Display the current battery size
my_electric_car.battery.describe_battery()

# Show the current range before upgrade
print("\nBefore upgrade:")
my_electric_car.battery.get_range()

# Upgrade the battery from 40 kWh to 65 kWh
my_electric_car.battery.upgrade_battery()

# Show the new range after upgrade
print("\nAfter upgrade:")
my_electric_car.battery.get_range()
'''

#----------------------------------------------9-10.---------------------------------------------------
# Imported Restaurant: Using your latest Restaurant class, store it in a module. Make a separate file
# that imports Restaurant. Make a Restaurant instance,
#and call one of Restaurant’s methods to show that the import statement is working properly.

# --- restaurant.py ---

'''
# Define a class to represent a Restaurant
class Restaurant:
    """A simple attempt to model a restaurant."""  # Docstring describing the class
    
    def __init__(self, restaurant_name, cuisine_type):
        """Initialize name and cuisine type attributes."""
        self.restaurant_name = restaurant_name  # Store the restaurant's name
        self.cuisine_type = cuisine_type        # Store the type of cuisine served

    def describe_restaurant(self):
        """Print a description of the restaurant."""
        print(f"Restaurant Name: {self.restaurant_name}")  # Display restaurant's name
        print(f"Cuisine Type: {self.cuisine_type}")        # Display cuisine type

    def open_restaurant(self):
        """Print a message indicating that the restaurant is open."""
        print(f"{self.restaurant_name} is now open for business!")  # Display open message
'''

# --- my_restaurant.py ---
'''
# Import the Restaurant class from the restaurant module
from restaurant import Restaurant  # Importing the class from another file

# Create an instance (object) of the Restaurant class
my_restaurant = Restaurant("The Gourmet Spot", "Italian")  # Initialize with name and cuisine

# Call one of the methods to verify that the import worked
my_restaurant.describe_restaurant()  # Display the restaurant's details

# Optionally, call another method to show more functionality
my_restaurant.open_restaurant()  # Print that the restaurant is open

'''


#-----------------------------------------------9-11.--------------------------------------------------
# Imported Admin: Start with your work from Exercise 9-8 (page 173). Store
#the classes User, Privileges, and Admin in one module. Create a separate file,
#make an Admin instance, and call show_privileges() to show that everything is
#working correctly.

# --- user_module.py ---

'''
# Define a class to represent a general user
class User:
    """A simple attempt to model a user profile."""  # Docstring describing the class

    def __init__(self, first_name, last_name, age, email, location):
        """Initialize user attributes."""
        self.first_name = first_name      # Store user's first name
        self.last_name = last_name        # Store user's last name
        self.age = age                    # Store user's age
        self.email = email                # Store user's email
        self.location = location          # Store user's location
        self.login_attempts = 0           # Default login attempts set to 0

    def describe_user(self):
        """Display a summary of the user's information."""
        print("\nUser Profile Summary:")                      # Print header
        print(f"First Name: {self.first_name}")               # Print first name
        print(f"Last Name: {self.last_name}")                 # Print last name
        print(f"Age: {self.age}")                             # Print age
        print(f"Email: {self.email}")                         # Print email
        print(f"Location: {self.location}")                   # Print location

    def greet_user(self):
        """Print a personalized greeting."""
        print(f"Hello, {self.first_name.title()} {self.last_name.title()}! Welcome back!")  # Personalized greeting


# Define a separate class to represent privileges of an admin
class Privileges:
    """A class to store a list of an admin's privileges."""  # Docstring for Privileges class

    def __init__(self, privileges=None):
        """Initialize the privileges attribute with a list."""
        if privileges is None:
            # Default privileges list if none provided
            self.privileges = [
                "can add post",
                "can delete post",
                "can ban user"
            ]
        else:
            self.privileges = privileges  # Use the provided list if available

    def show_privileges(self):
        """Display the administrator's set of privileges."""
        print("\nAdministrator Privileges:")  # Print header
        for privilege in self.privileges:     # Loop through privileges
            print(f"- {privilege}")           # Print each privilege


# Define an Admin class that inherits from User
class Admin(User):
    """A special kind of user with administrative privileges."""  # Docstring for Admin class

    def __init__(self, first_name, last_name, age, email, location):
        """Initialize the admin's attributes and attach privileges."""
        super().__init__(first_name, last_name, age, email, location)  # Call the parent class constructor
        self.privileges = Privileges()  # Create an instance of Privileges as an attribute of Admin

'''

# --- admin_test.py ---
'''
# Import the Admin class from the user_module file
from user_module import Admin  # Importing the Admin class

# Create an Admin instance
admin_user = Admin("Alice", "Johnson", 35, "alice.johnson@example.com", "New York")  # Create an admin object

# Call the method to describe the user
admin_user.describe_user()  # Display user details (inherited from User)

# Call the method to show privileges
admin_user.privileges.show_privileges()  # Show the admin's privileges (via Privileges class)
'''




#-----------------------------------------------9-12.--------------------------------------------------
# Multiple Modules: Store the User class in one module, and store the
#Privileges and Admin classes in a separate module. In a separate file, create
#an Admin instance and call show_privileges() to show that everything is still
#working correctly

# --- user.py ---

'''
# Define a class to represent a general user
class User:
    """A simple attempt to model a user profile."""  # Docstring explaining the purpose of this class

    def __init__(self, first_name, last_name, age, email, location):
        """Initialize user attributes."""
        self.first_name = first_name     # Store user's first name
        self.last_name = last_name       # Store user's last name
        self.age = age                   # Store user's age
        self.email = email               # Store user's email address
        self.location = location         # Store user's location
        self.login_attempts = 0          # Set default login attempts to 0

    def describe_user(self):
        """Display a summary of the user's information."""
        print("\nUser Profile Summary:")             # Print a header for readability
        print(f"First Name: {self.first_name}")      # Print user's first name
        print(f"Last Name: {self.last_name}")        # Print user's last name
        print(f"Age: {self.age}")                    # Print user's age
        print(f"Email: {self.email}")                # Print user's email
        print(f"Location: {self.location}")          # Print user's location

    def greet_user(self):
        """Print a personalized greeting for the user."""
        print(f"Hello, {self.first_name.title()} {self.last_name.title()}! Welcome back!")  # Personalized greeting
'''
# --- admin_module.py --
'''

# Import the User class from the user module
from user import User  # Importing the User class so Admin can inherit from it

# Define a class to represent privileges specific to an admin
class Privileges:
    """A class to store a list of an admin's privileges."""  # Docstring explaining purpose

    def __init__(self, privileges=None):
        """Initialize the privileges attribute with a list."""
        if privileges is None:
            # Default privileges if none provided
            self.privileges = [
                "can add post",
                "can delete post",
                "can ban user"
            ]
        else:
            self.privileges = privileges  # If a list is given, use it instead

    def show_privileges(self):
        """Display the administrator's set of privileges."""
        print("\nAdministrator Privileges:")  # Print header for clarity
        for privilege in self.privileges:     # Loop through each privilege
            print(f"- {privilege}")           # Display each privilege one by one


# Define a class Admin that inherits from User
class Admin(User):
    """A special type of user with administrative privileges."""  # Docstring explaining inheritance

    def __init__(self, first_name, last_name, age, email, location):
        """Initialize attributes of the parent class, and add privileges."""
        super().__init__(first_name, last_name, age, email, location)  # Initialize parent class attributes
        self.privileges = Privileges()  # Create an instance of Privileges as an attribute of Admin

'''


#-----------------------------------------------9-13.---------------------------------------------------
# Dice: Make a class Die with one attribute called sides, which has a
#default value of 6. Write a method called roll_die() that prints a random number between 1 and the number
# of sides the die has. Make a 6-sided die and
#roll it 10 times.
#Make a 10-sided die and a 20-sided die. Roll each die 10 times.

'''
# --- dice.py ---
# Import the random module to generate random numbers
import random  

# Define a class called Die
class Die:
    """A class representing a single die (used for rolling random numbers)."""  # Docstring explaining purpose

    def __init__(self, sides=6):
        """Initialize the die with a default number of sides (6)."""
        self.sides = sides  # Store the number of sides as an attribute (default is 6)

    def roll_die(self):
        """Simulate rolling the die and print a random number between 1 and the number of sides."""
        roll_result = random.randint(1, self.sides)  # Generate a random number between 1 and sides
        print(f"Rolled a {roll_result}")  # Display the random result
        

# --- Create and roll different dice ---

# Create a 6-sided die
six_sided_die = Die()  # Default is 6 sides
print("🎲 Rolling a 6-sided die 10 times:")  # Header for clarity
for roll in range(10):  # Roll 10 times using a for loop
    six_sided_die.roll_die()  # Call the roll_die method each time


# Create a 10-sided die
ten_sided_die = Die(10)  # Create a die with 10 sides
print("\n🎲 Rolling a 10-sided die 10 times:")  # Print header for clarity
for roll in range(10):  # Roll 10 times
    ten_sided_die.roll_die()  # Call the roll_die method


# Create a 20-sided die
twenty_sided_die = Die(20)  # Create a die with 20 sides
print("\n🎲 Rolling a 20-sided die 10 times:")  # Print header for clarity
for roll in range(10):  # Roll 10 times
    twenty_sided_die.roll_die()  # Call the roll_die method

'''


#-----------------------------------------------9-14.--------------------------------------------------
# Lottery: Make a list or tuple containing a series of 10 numbers and 5 letters.
#Randomly select 4 numbers or letters from the list and print a message saying that
#any ticket matching these 4 numbers or letters wins a prize.

'''
# --- lottery.py ---
# Import the random module to generate random selections
import random  

# Create a list containing 10 numbers and 5 letters (total 15 items)
# This list represents possible winning items in the lottery.
lottery_items = [1, 5, 9, 12, 16, 20, 25, 30, 35, 40, 'A', 'B', 'C', 'D', 'E']

# Use random.sample() to randomly select 4 unique items from the list
# sample() ensures no repetition in the selected items
winning_ticket = random.sample(lottery_items, 4)

# Print a header to make output clear
print("🎰 Winning Lottery Draw 🎰")

# Display the 4 randomly chosen winning numbers/letters
print("The winning ticket contains the following numbers/letters:")

# Print each selected item in a single line, separated by commas
print(", ".join(str(item) for item in winning_ticket))

# Print a message to describe what this means for a player
print("\nAny ticket matching these 4 numbers or letters wins a prize! 🏆")

'''
#-----------------------------------------------9-15.--------------------------------------------------
# Lottery Analysis: You can use a loop to see how hard it might be to win
#the kind of lottery you just modeled. Make a list or tuple called my_ticket. Write
#a loop that keeps pulling numbers until your ticket wins. Print a message reporting how many times the
# loop had to run to give you a winning ticket.

'''
# --- lottery_analysis.py ---
# Import the random module to help generate random draws
import random

# Create a list of possible lottery items (10 numbers + 5 letters)
# This list represents all possible values that can appear on a winning ticket.
lottery_items = [1, 5, 9, 12, 16, 20, 25, 30, 35, 40, 'A', 'B', 'C', 'D', 'E']

# Create your own lottery ticket (this is your chosen combination)
# It can include any 4 numbers/letters that also exist in lottery_items.
my_ticket = [5, 'C', 16, 25]

# Initialize a counter variable to count how many draws it takes to win
attempts = 0

# Use a while loop to simulate continuous draws until your ticket matches the winning one
while True:
    # Randomly select 4 unique items from the lottery list (the winning ticket)
    winning_ticket = random.sample(lottery_items, 4)
    
    # Increment the number of attempts with each draw
    attempts += 1

    # Check if your ticket matches the randomly drawn winning ticket
    if set(winning_ticket) == set(my_ticket):
        # If both sets match, you've won the lottery!
        print(f"🎉 Congratulations! Your ticket {my_ticket} matched the winning ticket {winning_ticket}!")
        print(f"It took {attempts} draws to win the lottery! 🏆")
        break  # Exit the loop after winning
    else:
        # Optional: You could print progress every 100,000 attempts (commented out to avoid spam)
        # if attempts % 100000 == 0:
        #     print(f"Checked {attempts} tickets so far... still not a winner!")

# Once loop ends, you know how many attempts it took to match your ticket

'''

#-----------------------------------------------9-16.--------------------------------------------------
# Python Module of the Week: One excellent resource for exploring the
#Python standard library is a site called Python Module of the Week. Go to
#https://pymotw.com and look at the table of contents. Find a module that looks
#interesting to you and read about it, perhaps starting with the random module.

# --- datetime_example.py ---
# Import the datetime module from Python's standard library
import datetime

# Get the current date and time using datetime.now()
# This returns a datetime object representing the current system time
current_time = datetime.datetime.now()

# Print the current date and time in its default format
print("Current date and time:", current_time)

# Extract only the current date (year, month, day)
today_date = current_time.date()
print("Today's date:", today_date)

# Extract only the current time (hour, minute, second)
current_hour = current_time.time()
print("Current time:", current_hour)

# You can also format the date/time into a custom human-readable format using strftime()
# %A = full weekday name, %B = full month name, %d = day, %Y = 4-digit year, %I:%M %p = 12-hour time with AM/PM
formatted_time = current_time.strftime("%A, %B %d, %Y - %I:%M %p")
print("Formatted date and time:", formatted_time)

# You can perform arithmetic with dates using timedelta (e.g., find a date 7 days later)
# timedelta allows you to add or subtract a duration from a date/time
future_date = current_time + datetime.timedelta(days=7)
print("Date 7 days from now:", future_date.strftime("%Y-%m-%d"))

# You can also calculate the difference between two dates
# Here we subtract today's date from a fixed date in the future
new_year = datetime.datetime(2026, 1, 1)
days_until_new_year = new_year - current_time
print(f"Days until New Year 2026:", days_until_new_year.days)

# End of program — this example demonstrates datetime basics: current time,
# formatting, date math, and differences between dates.
