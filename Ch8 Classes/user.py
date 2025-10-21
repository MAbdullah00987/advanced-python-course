# --- user.py ---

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
