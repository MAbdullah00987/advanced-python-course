
#------------------------------------------TRY IT YOURSELF---------------------------------------------



#----------------------------------------------11-1.--------------------------------------------------
#City, Country: Write a function that accepts two parameters: a city name
#and a country name. The function should return a single string of the form
#City, Country, such as Santiago, Chile. Store the function in a module called
#city_functions.py, and save this file in a new folder so pytest won’t try to run the
#tests we’ve already written.
#Create a file called test_cities.py that tests the function you just wrote.
#Write a function called test_city_country() to verify that calling your function
#with values such as 'santiago' and 'chile' results in the correct string. Run the
#test, and make sure test_city_country() passes.


'''
# city_functions.py
# Module that contains a helper function to format a city and country name.

def city_country(city, country):
    """
    Accept two parameters (city and country) and return a single formatted string:
    'City, Country' with proper capitalization.
    """
    # Remove leading/trailing whitespace from the city string
    city = city.strip()
    # Remove leading/trailing whitespace from the country string
    country = country.strip()
    # Convert city to title case (first letter capitalized for words)
    city = city.title()
    # Convert country to title case
    country = country.title()
    # Build the final string in the form 'City, Country' and return it
    return f"{city}, {country}"
'''

#-------------------------------------------11-2.------------------------------------------------------
#Population: Modify your function so it requires a third parameter, population.
#It should now return a single string of the form City, Country – population xxx,
#such as Santiago, Chile – population 5000000. Run the test again, and make sure
#test_city_country() fails this time.
#Modify the function so the population parameter is optional. Run the test,
#and make sure test_city_country() passes again.
#Write a second test called test_city_country_population() that verifies
##you can call your function with the values 'santiago', 'chile', and 'population
#=5000000'. Run the tests one more time, and make sure this new test passes.

# city_functions.py
# Module that provides a helper function to format a city and country,
# optionally including a population value.
'''
def city_country(city, country, population=None):
    """
    Accept a city and a country and return a formatted string.
    If 'population' is provided (not None), return:
        'City, Country - population 12345'
    Otherwise return:
        'City, Country'
    Both city and country are stripped of surrounding whitespace and title-cased.
    """
    # Remove leading/trailing whitespace from the city string
    city = city.strip()
    # Remove leading/trailing whitespace from the country string
    country = country.strip()
    # Convert the city to title case (e.g., 'santiago' -> 'Santiago')
    city = city.title()
    # Convert the country to title case (e.g., 'chile' -> 'Chile')
    country = country.title()

    # If a population was provided (not None), include it in the returned string
    if population is not None:
        # Build and return the string with population information
        return f"{city}, {country} - population {population}"
    # If no population provided, return the simple "City, Country" string
    return f"{city}, {country}"
'''



#-----------------------------------------11-3.-------------------------------------------------------
#Employee: Write a class called Employee. The __init__() method should
#take in a first name, a last name, and an annual salary, and store each of these
#as attributes. Write a method called give_raise() that adds $5,000 to the
#annual salary by default but also accepts a different raise amount.
#Write a test file for Employee with two test functions, test_give_default
#_raise() and test_give_custom_raise(). Write your tests once without using a
#fixture, and make sure they both pass. Then write a fixture so you don’t have to
#create a new employee instance in each test function. Run the tests again, and
#make sure both tests still pass.

'''
# employee.py
# This module defines the Employee class used in Exercise 11-3.

class Employee:
    """
    A simple Employee class that stores a first name, last name, and annual salary.
    It provides a method give_raise() to increase the employee's salary.
    """

    def __init__(self, first_name, last_name, annual_salary):
        # Store the first name provided by the caller
        self.first_name = first_name
        # Store the last name provided by the caller
        self.last_name = last_name
        # Store the annual salary provided by the caller
        self.annual_salary = annual_salary

    def give_raise(self, amount=5000):
        """
        Increase the employee's annual_salary by the given amount.
        If no amount is provided, add the default $5,000.
        """
        # Add the raise amount to the current annual salary
        self.annual_salary += amount
'''