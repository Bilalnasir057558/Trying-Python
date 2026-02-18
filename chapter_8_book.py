# Functions are blocks of code designed to do one specific
# task. When you want to perform a particular task that you
# have defined, you simply call the function. If you want to
# perform your task multiple times , you simply call the function.
# Functions make your programs easy to read, write, test and fix.


# Defining a Function
# def greet_user():
#     """Display a simple greeting."""
#     print("Hello!")
# greet_user()

# Passing Information to a Function
# def greet_user(username):
#     """Display a simple greeting."""
#     print(f"Hello, {username.title()}!")
# greet_user('bilal')
# greet_user('usman')

# EXERCISE
# 8.1
# def display_message():
#     print(f"I am learning about Functions in this chapter.")
# display_message()

# 8.2
# def favorite_book(title):
#     print(f"One of my favourite book is {title.title()}.")
# favorite_book("alice in wonderland")

# PASSING ARGUMENTS
# POSITION ARGUMENTS
# def describe_pet(animal_type, pet_name):
#     """Display information about a pet."""
#     print(f"\nI have a {animal_type}.")
#     print(f"My {animal_type}'s name is {pet_name.title()}.")
#
# describe_pet('dog', 'gabbar')
# describe_pet('cat', 'mano')
# These type of arguments are called Positional Arguments as they need to be in proper order.
# Order of arguments must matches the order of parameters.

# KEYWORD ARGUMENTS
# def describe_pet(animal_type, pet_name):
#     """Display information about a pet."""
#     print(f"\nI have a {animal_type}.")
#     print(f"My {animal_type}'s name is {pet_name.title()}.")
#
# describe_pet(animal_type='dog', pet_name='gabbar')
# describe_pet(pet_name='mano', animal_type='cat')

# A Keyword Argument is a name-value(parameter's name = argument's value) pair that you pass to a function.
# You don't need to worry about order. Python assigns it correctly to a parameter.

 # DEFAULT VALUES FOR A PARAMETER
# def describe_pet(pet_name, animal_type='dog'):
#     """Display information about a pet."""
#     print(f"\nI have a {animal_type}.")
#     print(f"My {animal_type}'s name is {pet_name.title()}.")
# describe_pet(pet_name='gabbar')

# Because an explicit argument for animal_type is provided, Python will ignore
# the parameter's default value.
# describe_pet(pet_name='mano', animal_type='cat')

# Equivalent function calls
# def describe_pet(pet_name, animal_type='dog'):
#     """Display information about a pet."""
#     print(f"\nI have a {animal_type}.")
#     print(f"My {animal_type}'s name is {pet_name.title()}.")
# # A dog named Willie.
# describe_pet('willie')
# describe_pet(pet_name='willie')
#
# # A hamster named Harry
# describe_pet('harry', 'hamster')
# describe_pet(animal_type='hamster', pet_name='harry')
# describe_pet(pet_name='harry', animal_type='hamster')

# EXERCISE
# 8.3
# def make_shirts(size, text):
#     print(f"I'm going to make a shirt of {size} size containing a text '{text}'.")
# make_shirts('large', 'Free Palestine')
# make_shirts(size = 'medium', text = 'Trust Yourself')

# 8.4
# def make_shirts(text = 'I love Python', size = 'large'):
#     print(f"\nI'm going to make a {size} size shirt containing the text '{text}'.")
# make_shirts()
# make_shirts(size= 'medium')
# make_shirts('Free Palestine', 'small')

# 8.5
# def describe_city(city, country = 'pakistan'):
#     print(f"{city.title()} is in {country.title()}.")
# describe_city('karachi')
# describe_city('lahore')
# describe_city('delhi', 'india')

# RETURN VALUES
# RETURNING A SIMPLE VALUE
# def get_formatted_name(first_name, last_name):
#     full_name = f"{first_name} {last_name}"
#     return full_name.title()
# name = get_formatted_name('bilal', 'nasir')
# print(name)

# MAKING AN ARGUMENT OPTIONAL
# def get_formatted_name(first_name, last_name, middle_name=''):
#     if middle_name:
#         full_name = f"{first_name} {middle_name} {last_name}"
#     else:
#         full_name = f"{first_name} {last_name}"
#     return full_name.title()
# name = get_formatted_name('bilal', 'nasir')
# print(name)
# name = get_formatted_name('bilal', 'nasir', 'ali')
# print(name)

# RETURNING A DICTIONARY
# def build_person(first_name, last_name):
#     person = {'first' : first_name, 'last' : last_name}
#     return person
# name = build_person('bilal', 'nasir')
# print(name)

# def build_person(first_name, last_name, age=None):
#     person = {'first' : first_name, 'last' : last_name}
#     if age:
#         person['age'] = age
#     return person
# name = build_person('bilal', 'nasir', age=19)
# print(name)

# USING A FUNCTION WITH A WHILE LOOP
# def get_formatted_name(first_name, last_name):
#     full_name = f"{first_name} {last_name}"
#     return full_name.title()
#
# while True:
#     print("\nPlease tell me your name:"
#           "\n(Enter 'q' to quit at any time)")
#     f_name = input('Enter first name : ')
#     if f_name == 'q':
#         break
#     l_name = input('Enter last name : ')
#     if l_name == 'q':
#         break
#     name = get_formatted_name(f_name, l_name)
#     print(f"\nHello, {name}!")

# EXERCISE
# 8.6
# def city_country(city, country):
#     return f"{city.title()}, {country.title()}."
#
# text = city_country('karachi', 'pakistan')
# print(text)
# text = city_country('delhi', 'india')
# print(text)
# text = city_country('mecca', 'saudi arabia')
# print(text)

# 8.7
# def make_album(name , album, songs=None):
#     info = {"artist's name" : name.title(), "album" : album.title()}
#     if songs:
#         info['total songs'] = songs
#     return info
#
# music = make_album('atif aslam', 'lyric')
# print(music)
# music = make_album('atif aslam','pyar')
# print(music)
# music = make_album('atif aslam', 'mashup')
# print(music)
# music = make_album('atif aslam', 'dunya', songs=6)
# print(music)

# 8.8
# def make_album(name , album):
#     info = {"artist's name" : name.title(), "album" : album.title()}
#     return info
# while True:
#     print("\nTell me Artist's names and albums"
#           "\n(Enter 'q' to quit at any time)")
#     artist = input("Artist's name : ")
#     if artist == 'q':
#         break
#     album_name = input("Album's name : ")
#     if album_name == 'q':
#         break
#     dict = make_album(artist, album_name)
#     print(dict)

# PASSING A LIST
# def greet_users(names):
#     for name in names:
#         print(f"Hello, {name.title()}!")
# usernames = ['bilal', 'usman', 'wahaj']
# greet_users(usernames)

# MODIFYING A LIST IN A FUNCTION
# code to move elements from one list to another without using functions
# designs = ['phone case', 'robot pendant', 'dodecahedron']
# completed_models = []
# while designs:
#     current_design = designs.pop()
#     print(f"Printing model: {current_design}")
#     completed_models.append(current_design)
# print(f"\nThe following models have been printed:")
# for design in completed_models:
#     print(design)

# We can reorganize this code by writing two functions,each of which does one specific job. This is more beneficial than
# using one function to do both jobs.
# This code is much organized and easier to understand, extend, maintain.

#def print_model(designs, completed_models):  # print_models() simulates printing the designs
#     while designs:
#         current_design = designs.pop()
#         print(f"Printing model: {current_design}")
#         completed_models.append(current_design)

# def show_model(completed_model): # show models that have been printed
#     print(f"\nThe following models have been printed:")
#     for design in completed_model:
#         print(design)
#
# designs = ['phone case', 'robot pendant', 'dodecahedron']
# completed_models = []
#
# print_model(designs, completed_models)
# show_model(completed_models)

# PRINTING A FUNCTION FROM MODIFYING A LIST
# IF we don't want to change our list, we can pass the copy of our list to the function.
# You can send a copy of a list to a function like this:
# function_name(list_name[:])
# The slice notation [:] makes a copy of the list to send to the function.

# def print_model(designs, completed_models):  # print_models() simulates printing the designs
#     while designs:
#         current_design = designs.pop()
#         print(f"Printing model: {current_design}")
#         completed_models.append(current_design)
#
# def show_model(completed_model): # show models that have been printed
#     print(f"\nThe following models have been printed:")
#     for design in completed_model:
#         print(design)
#
# designs = ['phone case', 'robot pendant', 'dodecahedron']
# completed_models = []
#
# print_model(designs[:], completed_models)
# show_model(completed_models)

# EXERCISE
# 8.9
# def show_messages(text_msgs):
#     for text_msg in text_msgs:
#         print(text_msg)
# messages = ['Hello', 'Good Morning', 'Nice to meet you']
# show_messages(messages)

# 8.10
# def show_messages(text_msgs):
#     print("Showing all messages:")
#     for text_msg in text_msgs:
#         print(text_msg)
#
# def send_messages(text_msgs, sent_messages):
#     """Print each message, and then move it to send messages."""
#     print("\nSending all messages:")
#     while text_msgs:
#         current_msg = text_msgs.pop()
#         print(current_msg)
#         sent_messages.append(current_msg)
#
# messages = ['Hello', 'Good Morning', 'Nice to meet you']
# sent_messages = []
# show_messages(messages)
# send_messages(messages,sent_messages)
#
# print("\nFinal lists:")
# print(messages)
# print(sent_messages)

# 8.11
# def show_messages(text_msgs):
#     print("Showing all messages:")
#     for text_msg in text_msgs:
#         print(text_msg)
#
# def send_messages(text_msgs, sent_messages):
#     """Print each message, and then move it to send messages."""
#     print("\nSending all messages:")
#     while text_msgs:
#         current_msg = text_msgs.pop()
#         print(current_msg)
#         sent_messages.append(current_msg)
#
# messages = ['Hello', 'Good Morning', 'Nice to meet you']
# sent_messages = []
# show_messages(messages)
# send_messages(messages[:],sent_messages)
#
# print("\nFinal lists:")
# print(messages)
# print(sent_messages)

# PASSING AN ARBITRARY NUMBER OF ARGUMENTS
# Sometimes you won’t know ahead of time how many arguments a function  needs to accept.
# def make_pizza(*toppings):
#     print(toppings)
#
# make_pizza('cheese')
# make_pizza('pepperoni', 'olives', 'mushrooms')
# The asterisk in the parameter name *toppings tells Python to make an
# empty tuple called toppings and pack whatever values it receives into this tuple.
# Now we loop through the toppings.
# def make_pizza(*toppings):
#     print("\nMaking a pizza with the following toppings: ")
#     for topping in toppings:
#         print(f"-{topping}")
#
# make_pizza('cheese')
# make_pizza('pepperoni', 'olives', 'mushrooms')

# MAKING POSITIONAL AND ARBITRARY ARGUMENTS
# If you want a function to accept several different kinds of arguments, the
# parameter that accepts an arbitrary number of arguments must be placed last in the function definition.
# def make_pizza(size, *toppings):
#     print(f"\nMaking a {size}-inch pizza with following toppings:")
#     for topping in toppings:
#         print(f"-{topping}")
# make_pizza(12, 'cheese')
# make_pizza(16, 'mushroom', 'olives', 'pepperoni')

# USING ARBITRARY KEYWORD ARGUMENTS
# If you want a function to accept several different kinds of arguments, the
# parameter that accepts an arbitrary number of arguments must be placed
# last in the function definition.
# The function build_profile() in the
# Functions 149
# following example always takes in a first and last name, but it accepts an
# arbitrary number of keyword arguments as well.
# def build_profile(first, last, **user_info):
#     """Build a dict. containing everything we know about a user"""
#     user_info['first_name'] = first
#     user_info['last_name'] = last
#     return user_info
# user_data = build_profile('Bilal', 'Nasir', location = 'Karachi', field = 'Engineering')
# print(user_data)
# The definition of build_profile() expects a first and last name, and
# then it allows the user to pass in as many name-value pairs as they want. The
# double asterisks before the parameter **user_info cause Python to create
# an empty dictionary called user_info and pack whatever name-value pairs
# it receives into this dictionary.

# EXERCISE
# 8.12
# def items_on_sandwich(*items):
#     print(f"\n\tSummary of the ordered Sandwich."
#           f"\nThe following items are added to the sandwich:")
#     for item in items:
#         print(f"-{item}")
# items_on_sandwich('cheese')
# items_on_sandwich('ketchup', 'chutni')
# items_on_sandwich('olives', 'chicken', 'mayo', 'garlic sauce')

# 8.13
# def build_profile(first, last, **user_info):
#     """Build a dict. containing everything we know about a user"""
#     user_info['first_name'] = first
#     user_info['last_name'] = last
#     return user_info
# user_data = build_profile('Bilal', 'Nasir', location = 'Karachi', field = 'Engineering', age= 19)
# print(user_data)

# 8.14
# def info_car(manufacturer, model, **info):
#     info['manufacturer_name'] = manufacturer
#     info['model'] = model
#     return info
# car = info_car('BMW', 'i7', color="Blue", tires="continental")
# print(car)

# STORING YOUR FUNCTIONS IN MODULES
# storing your functions in a separate file called a module and then importing that module into your main program
# IMPORTING AN ENTIRE MODULE
# see file pizza.py and making_pizza.py

# IMPORTING SPECIFIC FUNCTIONS
# from module_name import function_name
# from module_name import function_0, function_1, function_2
# from pizza import make_pizza
# make_pizza(16, 'cheese')
# make_pizza(12, 'pepperoni')

# USING AS TO GIVE A FUNCTION AN ALIAS( ALIAS MEANS SHORT NAME) (SYNTAX: from module_name import function_name as fn
# from pizza import make_pizza as mp
# mp(12, 'cheese')
# mp(16, 'pepperoni')

# USING AS TO GIVE A MODULE AN ALIAS (SYNTAX: import module_name as mn)
# import pizza as p
# p.make_pizza(12, 'cheese')
# p.make_pizza(16, 'olives')

# IMPORTING ALL FUNCTIONS IN A MODULE (SYNTAX: from module_name import *)
# from pizza import *
# make_pizza(12, 'cheese')
# make_pizza(16, 'olives')

# STYLING FUNCTIONS
# *descriptive names *lowercase letters and underscores
# *should contain a comment in docstring format to explain the code
# *no spaces on either side of = in default parameter and keyword argument
# def function_name(parameter_0, parameter_1='default value')
# function_name(value_0, parameter_1='value')
# *If a set of parameters causes a function’s definition to be longer than 79
# characters, press enter after the opening parenthesis on the definition line.
# On the next line, press tab twice to separate the list of arguments from the
# body of the function, which will only be indented one level.
# def function_name(
#         parameter_0, parameter_1, parameter_2,
#         parameter_3, parameter_4, parameter_5):
#     function body...
# All import statements should be written at the beginning of a file.

# EXERCISE
# 8.15 ( see printing_models and printing_functions)

# 8.16
# import pizza
# pizza.make_pizza(12, 'cheese', 'pepperoni')
#
# from pizza import make_pizza
# make_pizza(12, 'cheese')
#
# from pizza import make_pizza as mk
# mk(14, 'olives', 'cheese')
#
# import pizza as p
# p.make_pizza(21, 'tomato ketchup')
#
# from pizza import *
# make_pizza(20, 'chilli flakes', 'chicken')

