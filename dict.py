
# alien_0 = {'color':'green', 'points':5}
# print(alien_0['color'])
# new_points = alien_0['points']
# print(f"You just earned {new_points} points! ")
# alien_0['x_position'] = 0
# alien_0['y_position'] = 25
# print(alien_0)

# alien = {}
# alien['color'] = 'green'
# alien['points'] = 5
# print(alien)

# alien = {'color':'green'}
# print(f"The alien is {alien['color']}.")
#
# alien['color'] = 'yellow'
# print(f"The alien is now {alien['color']}.")

# alien = {'x_position':0, 'y_position':25, 'speed':'medium'}
# print(f"Original position : {alien['x_position']}")
#
# # Move the alien to the right.
# # Determine how far to move the alien based on its current speed.
# if alien['speed'] == 'slow':
#     x_increment = 1
# elif alien['speed'] == 'medium':
#     x_increment = 2
# else:
#     # This must be a fast alien.
#     x_increment = 3
#
#  # The new position is the old position plus the increment.
# alien['x_position'] = alien['x_position'] + x_increment
# print(f"New position : {alien['x_position']}")

# Removing key value pairs
# alien = {'color':'green', 'points':5}
# print(alien)
# del alien['color']
# print(alien)

# favourite_languages = {
#     'bilal':'python',
#     'sharim':'c++',
#     'salman':'java',
#     'faraz':'ruby',
#     }
# language = favourite_languages['bilal'].title()
# print(f"Bilal's favourite language is {language}")

# alien = {'color':'green', 'speed':'slow'}
# print(alien.get('point','No point value assigned!'))

# user = {
#     'username':'bilalnasir',
#     'first':'bilal',
#     'last':'nasir',
# }
# for key, value in user.items():
#     print(f"\nKey : {key}")
#     print(f"Value : {value}")

# fav_lan = {
#     'bilal':'python',
#     'faraz':'java',
#     'sadiq':'c++',
#     'ali':'ruby'
# }
# for name, language in fav_lan.items():
#     print(f"{name.title()}'s favourite language is {language.title()}.")

# for name in fav_lan.keys():
#     print(f"{name.title()}")

# You can choose to use the keys() method explicitly if it makes your code
# easier to read, or you can omit it if you wish.

# for name in fav_lan:
#     print(f"{name.title()}")

# Accessing values associated with any key
# fav_lan = {
#     'bilal':'python',
#     'faraz':'java',
#     'sadiq':'c++',
#     'ali':'ruby'
# }
# friends = ['sadiq', 'bilal']
# for name in fav_lan.keys():
#     print(f"Hi, {name.title()}")
#     if name in friends:
#         language = fav_lan[name].title()
#         print(f"\t{name.title()}, I see you love {language}!")

# fav_lan = {
#     'bilal':'python',
#     'faraz':'java',
#     'sadiq':'c++',
#     'ali':'ruby'
# }
#
# if 'zaeem' not in fav_lan.keys():
#     print(f"Zaeem , please take our poll! ")

# Looping Through a Dictionary’s Keys in a Particular Order
# fav_lan = {
#     'bilal':'python',
#     'faraz':'java',
#     'sadiq':'c++',
#     'ali':'ruby'
# }
# for names in sorted(fav_lan.keys()):
#     print(f"{names.title()}, thank you for taking the poll!")

# Looping Through All Values in a Dictionary Without keys
# fav_lan = {
#     'bilal':'python',
#     'faraz':'java',
#     'sadiq':'c++',
#     'ali':'python'
# }
# print("The following languages have been mentioned : ")
# for language in fav_lan.values():
#     print(f"{language.title()}")

 # To see each language chosen without repetition, we can use a set.
# fav_lan = {
#     'bilal': 'python',
#     'faraz': 'java',
#     'sadiq': 'c++',
#     'ali': 'python'
# }
# print(f"The following have been mentioned : ")
# for language in set(fav_lan.values()):
#     print(language.title())
#
# # Set
# set = {'python', 'ruby', 'java', 'c++'}
# print(set)
# print(type(set))

# A List of Dictionaries
# alien_0 = {'color':'yellow', 'points':5}
# alien_1 = {'color':'red', 'points':10}
# alien_2 = {'color':'blue', 'points':15}

# aliens = [alien_0, alien_1, alien_2]
#
# for alien in aliens:
#     print(alien)

#  In the following example we
#  use range() to create a fleet of 30 aliens.
# Make an empty list for storing aliens.
# aliens = []

# Make 30 green aliens.
# for i in range(30):
#     new_alien = {'color':'green', 'points':5, 'speed':'slow'}
#     aliens.append(new_alien)
#
# # Show the first 5 aliens.
# for alien in aliens[:5]:
#     print(alien)
# print('...')
#
# # Show how many aliens have been created.
# print(f"\nThe total number of aliens = {len(aliens)}")

# To change the first three aliens to yellow, medium speed aliens worth 10 points each, we
# could do this:
# aliens = []
# for i in range(30):
#     new = {'color':'green', 'points':5, 'speed':'slow'}
#     aliens.append(new)
#
# for alien in aliens[:3]:
#     if alien['color'] == 'green':
#         alien['color'] = 'yellow'
#         alien['speed'] = 'medium'
#         alien['points'] = 10
#
# for alien in aliens[:5]:
#     print(alien)
# print('...')

#  You could expand this loop by adding an elif block that turns yellow
# aliens into red, fast moving ones worth 15 points each.
# aliens = []
# for i in range(30):
#     new = {'color':'yellow', 'points':10, 'speed':'medium'}
#     aliens.append(new)
#
# for alien in aliens[:3]:
#     if alien['color'] == 'green':
#         alien['color'] = 'yellow'
#         alien['speed'] = 'medium'
#         alien['points'] = 10
#     elif alien['color'] == 'yellow':
#         alien['color'] = 'red'
#         alien['speed'] = 'fast'
#         alien['points'] = 15
#
# for alien in aliens[:5]:
#     print(alien)
# print('...')

#  A List in a Dictionary
# pizza = {
#     'crust':'thick',
#     'toppings':['mushroom', 'cheese']
# }
# print(f"You ordered {pizza['crust']}-crust pizza "
#     "with the following toppings :")
# for topping in pizza['toppings']:
#     print(f"\t{topping}")

# favourite_languages = {
#     'bilal':['python','c++'],
#     'salman':['c', 'java'],
#     'ali':['ruby'],
#     'faraz':['sql','kotlin'],
# }
# for name , languages in favourite_languages.items():
#     if len(languages) != 1:
#         print(f"{name.title()}'s favourite languages are :")
#     else:
#         print(f"{name.title()}'s favourite language is :")
#     for language in languages:
#         print(f"\t{language.title()}")

#  A Dictionary in a Dictionary
# users = {
#     'bilnasir':{
#         'first':'bilal',
#         'last':'nasir',
#         'location':'karachi'
#     },
#     'sadkandar':{
#         'first':'sadiq',
#         'last':'sikandar',
#         'location':'sargodha'
#     }
# }
# for username, user_info in users.items():
#     print(f"Username : {username}")
#     name = f"{user_info['first']} {user_info['last']}"
#     loc = user_info['location'].title()
#     print(f"\tFull name = {name.title()}")
#     print(f"\tLocation = {loc.title()}")






