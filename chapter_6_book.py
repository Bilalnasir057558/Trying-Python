# EXERCISE
# 6.1

info = {'first_name':'bilal', 'last_name':'nasir', 'age':19, 'city':'karachi'}
print(info['first_name'].title())
print(info['last_name'].title())
print(info['age'])
print(info['city'].title())

# 6.2
fav_no = {
    'bilal':8,
    'sadiq':7,
    'faraz':9,
    'salman':12,
    'ali':65,
    }
print(f"Bilal's favourite number is {fav_no['bilal']}")
print(f"Sadiq's favourite number is {fav_no['sadiq']}")
print(f"Faraz's favourite number is {fav_no['faraz']}")
print(f"Salman's favourite number is {fav_no['salman']}")
print(f"Ali's favourite number is {fav_no['ali']}")

# 6.3
glossary = {
    'string':'Set of characters',
    'method':'Action that python perform on a piece of code',
    'loop':'Repetition of instructions',
    'list':'Ordered collection of data',
    'dictionary':'Data containing key value pairs'
    }
word = 'string'
print(f"\n{word.title()}: {glossary[word]}")

word = 'method'
print(f"\n{word.title()}: {glossary[word]}")

word = 'loop'
print(f"\n{word.title()}: {glossary[word]}")

word = 'list'
print(f"\n{word.title()}: {glossary[word]}")

word = 'dictionary'
print(f"\n{word.title()}: {glossary[word]}")

# 6.4
glossary = {
    'string':'Set of characters',
    'method':'Action that python perform on a piece of code',
    'loop':'Repetition of instructions',
    'list':'Ordered collection of data',
    'dictionary':'Data containing key value pairs',
    'tuple':'Collection of data within parenthesis',
    'variable':'name given to a memory location which stores values',
    'operators':'Symbols used to perform operations on operands',
    'conditional test':'Comparison between two values',
    'float':'Data type containing decimal numbers',
    }
for word, definition in glossary.items():
    print(f"{word.title()}: {definition}.")

# 6.5
rivers = {
    'indus':'pakistan',
    'nile':'egypt',
    'ganga':'india'
}
for river, country in rivers.items():
    print(f"River {river.title()} runs through {country.title()}.")

print("\nThe following rivers have been mentioned : ")
for river in rivers.keys():
    print(f"- {river.title()}")
print("\nThe following countries have been mentioned : ")
for country in rivers.values():
    print(f"- {country.title()}")

# 6.6
fav_lan = {
    'bilal':'python',
    'usman':'java',
    'ali':'c++',
    'faraz':'ruby',
}
for name, language in fav_lan.items():
    print(f"{name.title()}'s favourite language is {language.title()}.")
print()
people = ['sharim', 'bilal', 'ali', 'salman']
for name in fav_lan.keys():
    if name in people:
        print(f"{name.title()}, thank you for taking the poll.")
    else:
        print(f"{name.title()}, what is your favourite programming language? ")

# # 6.7
# people = []
# info_1 = {
#     'first_name':'bilal',
#     'last_name':'nasir',
#     'age':19,
#     'city':'karachi',
# }
# info_2 = {
#     'first_name':'faraz',
#     'last_name':'ali',
#     'age':18,
#     'city':'larkana',
# }
# info_3 = {
#     'first_name':'sadiq',
#     'last_name':'sikandar',
#     'age':17,
#     'city':'sargodha',
# }
# people.append(info_1)
# people.append(info_2)
# people.append(info_3)
#
# for persons in people:
#     name = f"{persons['first_name'].title()} {persons['last_name'].title()}"
#     age = persons['age']
#     city = persons['city'].title()
#
#     print(f"{name}, of {city}, is {age} years old.")
#
# # 6.8
# pets = []
# pet1 = {
#     'animal_kind':'amphibian',
#     'name':'python',
#     'owner':'john',
#     'weight':25,
#     'diet':'bugs',
# }
# pet2 = {
#     'animal_kind':'mammal',
#     'name':'dog',
#     'owner':'eren',
#     'weight':15,
#     'diet':'meat',
# }
# pet3 = {
#     'animal_kind':'bird',
#     'name':'crow',
#     'owner':'emila',
#     'weight':3,
#     'diet':'plants',
# }
# pets.append(pet1)
# pets.append(pet2)
# pets.append(pet3)
# for pet in pets:
#     print(f"Here's what I know about {pet.get('name').title()}:")
#     for key, value in pet.items():
#         print(f"\t{key} : {value}")
#
# # 6.9
# favorite_places = {
#     'bilal':['turkey', 'saudi arabia', 'japan'],
#     'ali':['usa', 'china', 'switzerland'],
#     'faraz':['iran', 'canada', 'korea']
# }
# for name, places in favorite_places.items():
#     print(f"{name.title()}'s favorite places are :")
#     for place in places:
#         print(f"-{place.title()}")
#
# # 6.10
# fav_no = {
#     'bilal':[8, 69, 50],
#     'sadiq':[7, 14, 99],
#     'faraz':[9,35],
#     'salman':[12, 1, 100],
#     'ali':[65, 45, 19],
#     }
# for name, numbers in fav_no.items():
#     print(f"The favourite numbers of {name.title()} are :")
#     for number in numbers:
#         print(f"\t{number}")
#
# # 6.11
# cities = {
#     'karachi':{
#         'country':'pakistan',
#         'population':'30 million',
#         'fact':'industrial hub',
#     },
#     'istanbul':{
#         'country':'turkey',
#         'population':'5 million',
#         'fact':'tourist spot' ,
#     },
#     'beijing':{
#         'country':'china',
#         'population':'20 million',
#         'fact':'business city' ,
#     },
# }
# for name , info in cities.items():
#     print(f"\nInformation about {name.title()}:")
#     for key, value in info.items():
#        print(f"\t~{key.title()} = {value.title()}")
#
# # 6.12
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
# # adding key , value pairs in dictionary
# users.update({'farru':{'first':'faraz', 'last':'ali', 'location':'rahim yar khan'}})
# users.update({'alshah':{'first':'ali', 'last':'shah', 'location':'swat'}})
#
# for name, info in users.items():
#     print(f"\nUsername : {name.title()}")
#     full_name = f"{info.get('first')} {info.get('last')}"
#     address = info.get('location')
#     print(f"\t-Full name = {full_name.title()}")
#     print(f"\t-Location = {address.title()}")
#
# # changing the context of the program
# for name, info in users.items():
#     print(f"\n{info.get('first').title()} {info.get('last').title()} belongs to {info.get('location').title()}. His username is {name.title()}.")
