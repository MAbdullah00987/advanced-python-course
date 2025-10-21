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