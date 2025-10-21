# --- admin_test.py ---

# Import the Admin class from the user_module file
from user_module import Admin  # Importing the Admin class

# Create an Admin instance
admin_user = Admin("Alice", "Johnson", 35, "alice.johnson@example.com", "New York")  # Create an admin object

# Call the method to describe the user
admin_user.describe_user()  # Display user details (inherited from User)

# Call the method to show privileges
admin_user.privileges.show_privileges()  # Show the admin's privileges (via Privileges class)
