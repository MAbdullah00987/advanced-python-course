# Import the Restaurant class from the restaurant module
from restaurant import Restaurant  # Importing the class from another file

# Create an instance (object) of the Restaurant class
my_restaurant = Restaurant("The Gourmet Spot", "Italian")  # Initialize with name and cuisine

# Call one of the methods to verify that the import worked
my_restaurant.describe_restaurant()  # Display the restaurant's details

# Optionally, call another method to show more functionality
my_restaurant.open_restaurant()  # Print that the restaurant is open