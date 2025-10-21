# --- user_module.py ---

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
