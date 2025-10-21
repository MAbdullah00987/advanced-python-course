# --- admin_module.py ---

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
