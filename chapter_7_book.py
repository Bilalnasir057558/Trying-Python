# message = input("Tell me something , and I will repeat to you : ")
# print(message)
#
# name = input("Please enter your name : ")
# print(f"\nHello, {name}!")

# Multi line input
# prompt = "If you tell us who you are, we can personalize a message for you."
# prompt += f"\nWhat is your first name? "
#
# name = input(prompt)
# print(f"\nHello, {name}")

# Use of int() function
# age = int(input("How old are you? "))
# print(age >= 18)

# program that determines whether people are tall enough to ride a roller
# coaster
# height = int(input("How tall are you, in inches ? "))
# if height >= 48:
#     print("\nYou are tall enough to ride!")
# else:
#     print("\nYou will be able to ride when you're a little older.")

# number = int(input("Enter a number, and I will tell you if it is even or odd: "))
# if number % 2 == 0:
#     print(f"\nThe number {number} is even.")
# else:
#     print(f"\nThe number {number} is odd.")

# EXERCISE
# 7.1
# car = input("What kind of car do you want to rent? ")
# print(f"Let me see if I can find you a {car}.")

# 7.2
# people = int(input("How many people are in your group ? "))
# if people > 8:
#     print("\nYou will have to wait for a table!")
# else:
#     print("\nYour table is ready!")

# While loop
# current_number = 1
# while current_number <= 5:
#     print(current_number)
#     current_number += 1

# Letting the User Choose When to Quit
# the program makes a quick check before displaying the message
# and only prints the message if it does not match the quit value:

# prompt = "\nTell me something, and I will repeat it back to you: "
# prompt += "\nEnter 'quit' to end the program. "
# message = ""
# while message != 'quit':
#     message = input(prompt)
#     if message != 'quit':
#         print(message)

# Using a Flag
#  For a program that should run only as long as many conditions are true,
# you can define one variable that determines whether or not the entire program is active.
# This variable, called a flag, acts as a signal to the program.

# prompt = "\nTell me something, and I will repeat it back to you. "
# prompt += "\nEnter 'quit' to end the program. "
#
# active = True    # the variable 'active' is called a flag b/c
#                  # it determines whether the program is in active state or not.
# while active:
#     message = input(prompt)
#     if message != 'quit':
#         print(message)
#     else:
#         active = False

#  Using break to Exit a Loop
# program that asks the user about places they’ve
# visited. We can stop the while loop in this program by calling break as soon
# as the user enters the 'quit' value:
# prompt = "\nPlease enter the name of a city you have visited: "
# prompt += "\n(Enter 'quit' when you are finished.)"
#
# while True:
#     city = input(prompt)
#     if city == 'quit':
#         break
#     else:
#         print(f"I had love to go to {city.title()}.")

# Using continue in a Loop
#  loop that counts from 1 to 10 but prints only the odd numbers in that range
# n = 0
# while n < 10:
#     n += 1
#     if n % 2 == 0:
#         continue
#     else:
#         print(n)

# EXERCISE
# 7.4
# prompt = "\nEnter a pizza topping: "
# prompt += "\n(Enter 'quit' to exit)"
# while True:
#     topping = input(prompt)
#     if topping == 'quit':
#         break
#     else:
#         print(f"I will add {topping} to your pizza.")

# 7.5
# while True:
#     age = input("\nEnter your age : "
#                 "\n(Enter 'quit' to finish) : ")
#     if age != 'quit':
#         age = int(age)
#     else:
#         print("Program is finished!"
#               "\nGood bye!")
#         break
#     if 0 < age:
#         if age < 3:
#             ticket = 0
#         elif age < 13:
#             ticket = 12
#         else:
#             ticket = 15
#         print(f"The price of your ticket is {ticket}$.")
#     else:
#         print("Invalid age! Enter correct age!")


# 7.6

# Use a conditional test in the while statement to stop the loop.
# prompt = "\nEnter a pizza topping: "
# prompt += "\n(Enter 'quit' to exit) "
# topping = ""
# while topping != 'quit':
#     topping = input(prompt)
#     if topping != 'quit':
#         print(f"I will add {topping} to your pizza.")

# Use an active variable to control how long the loop runs.
# prompt = "\nEnter a pizza topping: "
# prompt += "\n(Enter 'quit' to exit) "
# active = True
# while active:
#     topping = input(prompt)
#     if topping == 'quit':
#         active = False
#     else:
#         print(f"I will add {topping} to your pizza.")

# Use a break statement to exit the loop when the user enters a 'quit' value
# prompt = "\nEnter a pizza topping: "
# prompt += "\n(Enter 'quit' to exit)"
# while True:
#     topping = input(prompt)
#     if topping == 'quit':
#         break
#     else:
#         print(f"I will add {topping} to your pizza.")

# 7.7
# i = 1
# while True:
#     print(i)

#  Using a while Loop with Lists and Dictionaries

# Moving Items from One List to Another
#  while loop to pull users from the list of
# unconfirmed users as we verify them and then add them to a separate list of
# confirmed users.
# unconfirmed_users = ['bilal', 'usman', 'wahaj']
# confirmed_users = []
#
# while unconfirmed_users:
#     current_user = unconfirmed_users.pop()
#     print(f"Verifying user: {current_user.title()}")
#     confirmed_users.append(current_user)
# print(f"\nThe following users have been confirmed: ")
# for confirmed_user in confirmed_users:
#     print(confirmed_user.title())

#  Removing All Instances of Specific Values from a List
# pet = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
# print(pet)
# while 'cat' in pet:
#     pet.remove('cat')
# print(pet)

#  Filling a Dictionary with User Input
# responses = {}
#
# #  # Set a flag to indicate that polling is active.
# polling_active = True
# while polling_active:
#     #  Prompt for the person's name and response.
#     name = input("Enter your name : ")
#     response = input("Which mountain would you like to climb : ")
#
#     #  Store the response in the dictionary.
#     responses[name] = response
#
#     #  Find out if anyone else is going to take the poll.
#     more_response = input(f"\nDo you want more people to give their responses?(yes/no) : ")
#     if more_response.lower() == 'no':
#         polling_active = False
#
# # Polling is complete. Show the results.
# print("\n-----Polling Data-----")
# for name, response in responses.items():
#     print(f"{name.title()} would like to climb {response.title()}.")

# EXERCISE
# 7.8
# sandwich_orders = ['cheese', 'chicken', 'kabab', 'vegetable', 'club', 'chocolate']
# finished_sandwiches = []
#
# while sandwich_orders:
#     made_sandwich = sandwich_orders.pop()
#     print(f"I made your {made_sandwich.title()} sandwich.")
#     finished_sandwiches.append(made_sandwich)
#
# print(f"\n---List of Sandwiches Made---")
# for finished_sandwich in finished_sandwiches:
#     print(f"-{finished_sandwich.title()} Sandwich")

# 7.9
# finished_sandwiches = []
# # sandwich_orders = ['cheese', 'pastrami', 'kabab', 'pastrami', 'club', 'pastrami']
# # print(f"Sorry, we are out of Pastrami today.")
# #
# # while 'pastrami' in sandwich_orders:
# #     sandwich_orders.remove('pastrami')
# #
# # print()
# # while sandwich_orders:
# #     made_sandwich = sandwich_orders.pop()
# #     print(f"I'm working on {made_sandwich.title()} sandwich.")
# #     finished_sandwiches.append(made_sandwich)
# #
# # print(f"\n---Finished Sandwiches---")
# # for finished_sandwich in finished_sandwiches:
# #     print(f"-{finished_sandwich.title()}")

# 7.10
# responses = {} # Responses will be stored in the form {name: place}.
# name_prompt = "What is your name? "
# place_prompt = "If you could visit one place in the world, where would you go? "
# continue_prompt = f"\nWould you like to let someone else respond? (yes/no) "
# while True:
#     # Ask the user where they'd like to go.
#     name = input(name_prompt)
#     place = input(place_prompt)
#
#     # Store the response.
#     responses[name] = place
#
#     # Ask if there's anyone else responding.
#     message = input(continue_prompt)
#     if message.lower() != 'yes':
#         break
#
# # Show results of the survey.
# print(f"\n---Results---")
# for name , place in responses.items():
#     print(f"{name.title()} would like to visit {place.title()}.")



