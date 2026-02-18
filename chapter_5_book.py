# # # EXERCISE
# # # 5.1
# name="bilal"
# print("Is name == 'bilal'? I predict True.")
# print(name == 'bilal')
# age=19
# print("Is age == 19? I predict True.")
# print(age == 19)
# level=13
# print("Is level == 13? I predict True.")
# print(level == 13)
# city="karachi"
# print("Is city == 'karachi'? I predict True.")
# print(city == 'karachi')
# country="pakistan"
# print("Is country == 'pakistan'? I predict True.")
# print(country == 'pakistan')
# grade="A"
# print("Is grade == 'A+'? I predict False.")
# print(grade == 'A+')
# school="Beacon house School"
# print("Is school == 'Fauji Foundation School'? I predict False.")
# print(school == 'Fauji Foundation School')
# college="Commecs College"
# print("Is college == 'Adamjee College'? I predict False.")
# print(college == 'Adamjee College')
# university="karachi university"
# print("Is university == 'NED University'? I predict False.")
# print(university == 'NED University')
# field="Electrical Engineering"
# print("Is field == 'Software Engineering'? I predict False.")
# print(field == 'Software Engineering')
# #
# # # 5.2
# name="Bilal"
# print(name == "Bilal")
# print(name != "Bilal")
#
# print(name.lower() == "bilal")
# print(name.lower() == "Bilal")
#
# n1=int(input("Enter first number : "))
# n2=int(input("Enter second number : "))
# print("Numbers are equal =",n1 == n2)
# print("Numbers are not equal =",n1 != n2)
# print("First number is greater than the second : ",n1>n2)
# print("First number is less than the second : ",n1<n2)
# print("First number is greater than or equal to the second : ",n1>=n2)
# print("First number is less than or equal to the second : ",n1<=n2)
#
# age=int(input("Enter your age : "))
# marks=float(input("Enter your marks : "))
# print(age>=17 and marks>=86)
# print(age>=17 or marks>=86)
#
# list=['table', 'chair', 'books', 'school']
# item='chair'
# if item in list:
#     print(f"{item.title()} is present in our list.")
#
# item='bike'
# if item not in list:
#     print(f"{item.title()} is not present in our list.")
#
# # # 5.3
# # Passing version
#
# alien_color = "green"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
#
# # Failing version
#
# alien_color = "red"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
# #
# # # 5.4
# # if block runs
#
# alien_color = "green"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
# else:
#     print("Congratulations, you have earned 10 points!")
#
# # else block runs
#
# alien_color = "red"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
# else:
#     print("Congratulations, you have earned 10 points!")
#
# # 5.5
# # if block runs
# alien_color = "green"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
# elif alien_color == "yellow":
#     print("Congratulations, you have earned 10 points!")
# else:
#     print("Congratulations, you have earned 15 points!")
#
# # elif block runs
# alien_color = "yellow"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
# elif alien_color == "yellow":
#     print("Congratulations, you have earned 10 points!")
# else:
#     print("Congratulations, you have earned 15 points!")
#
# # else block runs
# alien_color = "red"
# if alien_color == "green":
#     print("Congratulations, you have earned 5 points!")
# elif alien_color == "yellow":
#     print("Congratulations, you have earned 10 points!")
# else:
#     print("Congratulations, you have earned 15 points!")
#
# # 5.6
# age = int(input("Enter your age : "))
# if age < 2:
#     print("You're a baby!")
# elif age < 4:
#     print("You're a toddler!")
# elif age < 13:
#     print("You're a kid!")
# elif age < 20:
#     print("You're a teenager!")
# elif age < 65:
#     print("You're a adult!")
# else:
#     print("You're an elder!")
# #
# # # 5.7
# favourite_fruits = ['apples', 'bananas', 'oranges']
# if 'apples' in favourite_fruits:
#     print("I really like apples!")
# if 'bananas' in favourite_fruits:
#     print("I really like bananas!")
# if 'oranges' in favourite_fruits:
#     print("I really like oranges!")
# if 'watermelons' in favourite_fruits:
#     print("I really like watermelons!")
# if 'pineapples' in favourite_fruits:
#     print("I really like pineapples!")
#
# # 5.8
# usernames = ['bilal', 'usman', 'admin', 'faraz', 'sadiq']
# for username in usernames:
#     if username == 'admin':
#         print(f"Hello {username.title()}, would you like to see a status report?")
#     else:
#         print(f"Hello {username.title()}, thank you for logging in again.")
#
# # 5.9
# usernames = []
# if usernames:
#     for username in usernames:
#         if username == 'admin':
#             print(f"Hello {username.title()}, would you like to see a status report?")
#         else:
#             print(f"Hello {username.title()}, thank you for logging in again.")
# print(f"We need to find some users!")
#
# # 5.10
# current_users = ['bilal', 'Usman', 'admin', 'faraz', 'sadiq']
# new_users = ['wahaj', 'usman', 'ali', 'Bilal', 'zaeem']
#
# current_users_lower = [user.lower() for user in current_users]
#
# for new_user in new_users:
#     if new_user.lower() in current_users_lower:
#         print(f"Sorry {new_user}, username already existed!")
#     else:
#         print(f"Great {new_user}, username is available!")
#
# # 5.11
# nums = list(range(1, 10))
#
# for number in nums:
#     if number == 1:
#         print("1st")
#     elif number == 2:
#         print("2nd")
#     elif number == 3:
#         print("3rd")
#     else:
#         print(f"{number}th")

