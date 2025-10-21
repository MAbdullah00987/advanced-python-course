# main.py
# --- Main program demonstrating different import styles ---

# 1. Import the entire module
import greet_functions
greet_functions.greet_user("Alice")   # Call with module name


# 2. Import just the function directly
from greet_functions import greet_user
greet_user("Bob")   # Call directly, no module name needed


# 3. Import the function with an alias
from greet_functions import greet_user as gu
gu("Charlie")   # Call using alias


# 4. Import the module with an alias
import greet_functions as gf
gf.greet_user("Diana")   # Call function through module alias


# 5. Import everything from the module
from greet_functions import *
greet_user("Eve")   # Call directly, works same as (2)
