# players=['ali', 'bilal', 'saqib', 'sadiq', 'faraz']

# print("Here are the first three players on my team : ")
# for player in players[:3]:
#     print(player.title())

# my_foods=['biryani', 'karahi', 'pizza', 'zinger']
# friends_foods=my_foods[:]
# my_foods.append('pulao')
# friends_foods.append('cake')
# print("My favourite foods are: ")
# print(my_foods)
# print("\nMy friend's favourite foods are :")
# print(friends_foods)


# my_foods=['biryani', 'karahi', 'pizza', 'zinger']
# friends_foods=my_foods
# my_foods.append('pulao')
# friends_foods.append('cake')
# print("My favourite foods are: ")
# print(my_foods)
# print("\nMy friend's favourite foods are :")
# print(friends_foods)
# dimensions=(200,50)
# print("The original dimension : ")
# for dimension in dimensions:
#     print(dimension)
# dimensions=(400,100)
# print("\nModified dimensions :")
# for dimension in dimensions:
#     print(dimension)
 
# 4.13
# foods=('biryani', 'karahi', 'pizza', 'burger', 'ice cream')
# print("Foods offered by restaurant:")
# for food in foods:
#     print(f"- {food.title()}")
# # foods[0]='pulao'
# foods=('pulao', 'qorma', 'pizza', 'burger', 'ice cream')
# print("\nRevised Menu:")
# for food in foods:
#     print(f"- {food.title()}")
# EXERCISE 

# simple if statement
# if conditional test:
#     do something
# age=17
# if age>=18:
#     print("You are old enough to vote!")
#     print("Have you registered to vote yet?")
# else:
#     print("Sorry , you are too young to vote.")
#     print("Please register to vote as soon as you turn 18!")

# age=12
# if age<4:
#     print("Your admission cost is $0.")
# elif age<18:
#     print("Your admission cost is $25.")
# else:
#     print("Your admission cost is $40.")

# # Revised easier version
# age = 17
# if age<4:
#     price = 0
# elif age<18:
#     price = 25
# else:
#     price = 40
# print(f"Your admission cost is ${price}.")

# age = 12
# if age<4:
#     price = 0
# elif age<18:
#     price = 25
# elif age<65:
#     price = 40
# else:
#     price = 20
# print(f"Your admission cost is ${price}.")

# age = 66
# if age<4:
#     price = 0
# elif age<18:
#     price = 25
# elif age<65:
#     price = 40
# elif age>=65:
#     price = 20
# print(f"Your admission cost is ${price}.")

# requested_toppings=['mushrooms', 'cheese']
# if 'mushrooms' in requested_toppings:
#     print("Adding mushrooms.")
# if 'olives' in requested_toppings:
#     print("Adding olives.")
# if 'cheese' in requested_toppings:
#     print("Adding cheese.")
# print("\nFinished making your pizza!")
# requested_toppings = ['mushroom', 'green pepper', 'cheese']
# for requested_topping in requested_toppings:
#     if requested_topping == 'green pepper':
#         print("Sorry, we are out of green pepper right now.")
#     else:
#         print(f"Adding {requested_topping}")
# print("\nFinished making your pizza!")

# requested_toppings = []
# if requested_toppings:
#     for requested_topping in requested_toppings:
#         print(f"Adding {requested_topping}")
# print("\nAre you sure you want a plain pizza?")

# available_toppings = ['mushroom', 'olives', 'green peppers'
#                       'pineapple', 'cheese']
# requested_toppings = ['mushroom', 'french fries', 'cheese']
# for requested_topping in requested_toppings:
#     if requested_topping in available_toppings:
#         print(f"Adding {requested_topping}")
#     else:
#         print(f"Sorry, we don't have {requested_topping}")
# print("\nFinished making your pizza.")

