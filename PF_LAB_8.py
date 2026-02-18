# str = 'hello'
# print(str[:2])
# print(str[3:4])
# print(str[-3:-1])
# print(str[-3:])


# message = "This message is top secret and should not be divulged to anyone without top secret clearance"
# print(message.find('top secret'))
# print(message.count('top secret'))
# print(message.replace('top', 'no'))

# msg = 'top secret'
# print(msg.capitalize())
# print(msg.upper())
# print(msg.split())
#
# x = '2;3;5;7;11;13'
# print(x.split(';'))

# table = str.maketrans('abcdef', 'uvwxyz')
# print('fad'.translate(table))
# print('desktop'.translate(table))

# s = ' hahjkafk '
# print(s.strip())

# n = 5
# r = 5/3
# name = 'tera'
# print(n,r,name,sep=';')
# print(n, r, name, sep='\n')

# names = ['Joe', 'Sam', 'Tim', 'Ann']
# for name in names:
#     print(name, end='!')

# week_day = 'Wednesday'
# month = 'March'
# day = 10
# year = 2010
# hour = 11
# minute = 33
# second = 45
# print('{}, {} {}, {} at {}:{}:{}'.format(week_day, month, day, year, hour, minute, second))

# print('{0:3}, {1:5}'.format(12,354))

# first = 'Bill'
# last = 'Gates'
# print('{:10}{:10}'.format(first, last))

# print('{:8.4}'.format(1000/3))

# n = 10
# print('{:b}'.format(n))
# print('{:c}'.format(n))
# print('{:d}'.format(n))
# print('{:x}'.format(n))

# print('{:6.2f}'.format(5/3))
# print('{:e}'.format(5/3))

# def growthrates(n):
#     """print values of below 3 functions for i = 1, ..., n"""
#     print(' i   i**2   i**3   2**i')
#     formatStr = '{0:2d} {1:6d} {2:6d} {3:6d}'
#     for i in range(1, n+1):
#         print(formatStr.format(i, i**2, i**3, 2**i))
# growthrates(10)


# students = []
# students.append(['nasir', 'bilal', 'junior', 3.23])
# students.append(['ali', 'usama', 'senior', 3.25])
# students.append(['khan', 'wahaj', 'junior', 2.8])
# students.append(['agha', 'salman', 'expert', 3.4])
# students.append(['imran', 'ahad', 'junior', 4.0])
# print(roster(students))
# import time


# print(time.time())
# print(time.gmtime())
# print(time.localtime())
# print(time.strftime("%A %B/%d/%Y %I:%M:%S %p", time.localtime()))


# PROGRAMMING EXERCISE
# QUESTION 1
import time
# sample_time = time.strptime("2018-07-13 21:40", "%Y-%m-%d %H:%M")
# # a)
# print(time.strftime("%A, %B %d %Y", sample_time))
# # b)
# print(time.strftime("%I:%M %p Central Daylight Time on %m/%d/%Y", sample_time))
# # c)
# print(time.strftime("I will meet you on %a %B %d at %I:%M %p.", sample_time))

# QUESTION 2
# forecast = "It will be a sunny day today"
# # (a)
# count = forecast.count("day")
# # (b)
# weather = forecast.find("sunny")
# # (c)
# change = forecast.replace("sunny", "cloudy")

# print(count)
# print(weather)
# print(change)

# QUESTION 3
# def even(n):
#     result = []
#     for i in range(2, n+1):
#         if i % 2 == 0 or i % 3 == 0:
#             result.append(str(i))
#     print(",".join(result))
# even(17)

# QUESTION 4
# first = 'John'
# last = 'Doe'
# street = 'Main Street'
# number = 123
# city = 'AnyCity'
# state = 'AS'
# zipcode = '09876'
# print(f"{first} {last}"
#       f"\n{number} {street}"
#       f"\n{city}, {state} {zipcode}")

# QUESTION 5
# (a)
# message = "The secret of this message is that it is secret."
# # (b)
# length = len(message)
# # (c)
# count = message.count("secret")
# # (d)
# censored = message.replace("secret", "xxxxxx")
#
# print(message)
# print(length)
# print(count)
# print(censored)

# QUESTION 6
# def month(n):
#     string = "JanFebMarAprMayJunJulAugSepOctNovDec"
#     start = (n - 1) * 3
#     return string[start : start + 3]
# print(month(1))
# print(month(11))

# QUESTION 7
# def cheer(team_name):
#     upper_team_name = " ".join(team_name.upper())
#     capital_team_name = team_name.capitalize()
#
#     print(f"How do you spell winner?"
#           f"\nI know, I know!"
#           f"\n{upper_team_name}!"
#           f"\nAnd that's how you spell winner!"
#           f"\nGo {capital_team_name}!")
# cheer("uitians")
