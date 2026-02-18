# Lab 1
# name = input("Enter name : ")
# age = int(input("Enter age : "))
# year = (2024-age) + 100
# print(f"{name.title()}, you will be 100 years old in {year}.")
from idlelib.sidebar import LineNumbers
from random import random, shuffle, sample

# print("Twinkle, twinkle, little star,\n\tHow I wonder what you are!"
#       "\n\t\tUp above the world so high,\n\t\tLike a diamond in the sky."
#       "\nTwinkle, twinkle, little star,"
#       "\n\t How I wonder what you are")

# import datetime
# now = datetime.datetime.now()
# # print(now.strftime("%Y-%m-%d %H:%M:%S"))
# print(now)

# from math import *
# r = float(input("Enter radius : "))
# area = pi * r**2
# print("area of circle : ", area)
#
# f_name = input('Enter your first name : ')
# l_name = input('Enter your last name : ')
# print(f"\t\t--Your Name in Reverse Order--")
# print(l_name.title(), f_name.title())

# import calendar
# y = int(input('Enter year : '))
# m = int(input('Enter month : '))
# print(calendar.month(y, m))

# tc = float(input('Enter the temperature in Centigrade : '))
# tf = (tc * 9/5) + 32
# print('Temperature in Fahrenheit', tf)

# tf = float(input('Enter the temperature in Fahrenheit : '))
# tc = (tf - 32) * 5/9
# print('Temperature in Centigrade', tc)

# l = float(input('Enter length of rectangle : '))
# b = float(input('Enter breadth of rectangle : '))
# a = l*b
# print('Area of Rectangle is', a)

# from math import *
# r = float(input('Enter the radius of the sphere : '))
# a = 4/3 * pi * r**3
# print('Area of Sphere is', a)

# name = input('Enter name : ')
# print(f"{name.upper()}\n{name.title()}\n{name.lower()}")

# p = float(input('Enter the principal amount : '))
# t = float(input('Enter the time period : '))
# r = float(input('Enter the rate : '))
# a = p * (1 + r/100)**t
# c = a-p
# print('Compound Interest', c)

# Lab 2
# print(min(34.99, 29.95, 31.50))
# print(abs(54-57))
# print(2**10)
# print(403%73)
# print((23+19+31)/3)
# print(403//73)

# name = input('Enter the name : ')
# print(f"Hello {name.title()}")

# p = float(input('Enter the principal amount : '))
# r = float(input('Enter the rate : '))
# t = float(input('Enter the time : '))
# s = (p * t * r) / 100
# print(f"Simple Interest = {s}")

# calls = int(input('Enter the number of calls : '))
# if 0 < calls <= 100:
#     bill = 2000
# elif calls <= 150:
#     bill = 2000 + (calls - 100) * 0.60
# elif calls <= 200:
#     bill = 2000 + 50 * 0.60 + (calls - 150) * 0.50
# else:
#     bill = 2000 + 50 * 0.60 + 50 * 0.50 + (calls - 200) * 0.40
# print(f"Monthly Telephone Bill = {bill}")

# n1 = input('Enter the first number : ')
# n2 = input('Enter the last number : ')
# print('\t\t--Original Values--')
# print(f"Number 1 = {n1}\nNumber 2 = {n2}")
# n1, n2 = n2, n1
# print('\t\t--Swapped Values--')
# print(f"Number 1 = {n1}\nNumber 2 = {n2}")

# Lab 3
# x = ['ahmed', 'bashir']
# y = ['ahmed', 'bashir']
# z = x
# print(x is z) # Identity Operators
# print(z is x)
# print(x is y) because of different memory locations
# print(x == y)
# print(x is not z)
# print(x is not y)
# print(x != y)

# x = ['faisal', 'wasim']
# print('faisal' in x) # Membership Operators
# print('bilal' not in x)

# from math import *
# velocity = float(input('Give initial velocity to fire at (in m/s) : '))
# angle = float(input('Give angle to fire at (in degree) : '))
# gravity = 9.8
# distance = float(input('Give distance from the structure (in meter) : '))
# angle_rad = radians(angle)
# vx = velocity * cos(angle_rad)
# vy = velocity * sin(angle_rad)
# time = distance / vx
# final_vy = vy - (gravity * time)
# final_velocity = sqrt(vx ** 2 + final_vy ** 2)
# print("\t\t--Results--")
# print(f"Time to reach the structure = {time:.2f} seconds")
# print(f"Total Velocity = {final_velocity:.2f} m/s")

# r1 = 0.5
# r2 = 1
# r3 = 2
# w = 10
# print(f"Linear velocity of a point located {r1} m from the center = {r1*w} m/s")
# print(f"Linear velocity of a point located {r2} m from the center = {r2*w} m/s")
# print(f"Linear velocity of a point located {r3} m from the center = {r3*w} m/s")

# from math import *
# r1 = 5
# r2 = 10
# w = 5000
# w_rs = 5000/60
# w_rads = w_rs * 2 * pi
# print(f"Linear velocity of a point located {r1} cm from the center = {r1*w_rads} m/s")
# print(f"Linear velocity of a point located {r2} m from the center = {r2*w_rads} m/s")

# r = 30
# r_m = 30/100
# v = 10
# print(f'Magnitude of angular velocity = {v/r_m} rad/s')

# d = 50
# r = 50/2
# r_m = r/100
# t = 1
# distance = 10
# v = distance/t
# print(f"Angular Speed = {v/r_m} rad/s")

# from math import *
# w = 120
# w_rs = 120/60
# w_rads = w_rs * 2 * pi
# r = 20
# r_m = 20/100
# t = 10
# v = r_m * w_rads
# print(f"Distance = {v*t} m ")

# initial_velocity = 50
# acceleration = 10
# t = 2
# final_velocity = initial_velocity + (acceleration * t)
# d = (final_velocity**2 - initial_velocity**2) / (2 * acceleration)
# print(f"Distance = {d} miles/hr")
# print(f"Distance = {d*1609.34} m ")

# from math import *
# h = 100
# g = 32
# vi = 0
# vf = sqrt((2 * g * h) + (vi ** 2))
# print(f"Stone will hit the ground with the velocity of {vf} ft/s")
# print(f"Stone will hit the ground with the velocity of {vf*0.3048} m/s")

# Lab 4
# l_limit = int(input('Enter lower limit : '))
# u_limit = int(input('Enter upper limit : '))
# for number in range(l_limit, u_limit+1):
#     if number > 1:
#         for i in range(2, number):
#             if number % i == 0:
#                 break
#         else:
#             print(number)

# l_limit = int(input('Enter lower limit : '))
# u_limit = int(input('Enter upper limit : '))
# sum = 0
# for i in range(l_limit, u_limit+1):
#     sum += i
# print(f"Sum of numbers from {l_limit} to {u_limit} is {sum}")

# row = int(input('Enter number of rows : '))
# col = int(input('Enter number of columns : '))
# list = [[0 for i in range(col)] for j in range(row)]
# for r in range(row):
#     for c in range(col):
#         list[r][c] = r*c
# for i in list:
#     print(i)

# data = [3, 2.3, 5+4j, True, 'bilal', (3, 2), ['a', 'b'], {'color':'blue', 'name':'bilal'}]
# for i in data:
#     print(type(i))

# for i in range(0, 257):
#     print(f"{i} = {chr(i)}", end="\t")

# for i in range(0, 17):
#     print(f"Binary value of {i} = {bin(i)}\nOctal value of {i} = {oct(i)}"
#           f"\nHexadecimal value of {i} = {hex(i)}")

# n = 5
# for i in range(n):
#     for j in range(i+1):
#         print('*', end=" ")
#     print()
# for i in range(n-1, 0, -1):
#     for j in range(i):
#         print('*', end=" ")
#     print()

# string = input('Enter the string : ')
# v = "AEIOUaeiou"
# count = 0
# for i in string:
#     if i in v:
#         count += 1
# print(f"Total vowels = {count}")

# from cmath import *
# a = int(input('Enter a = '))
# b = int(input('Enter b = '))
# c = int(input('Enter c = '))
# if a == 0:
#     print('Division by Zero!')
# else:
#     x1 = (-b + sqrt(b**2 - 4*a*c)) / 2*a
#     x2 = (-b - sqrt(b**2 - 4*a*c)) / 2*a
#     print(f"x1 = {x1}\nx2 = {x2}")

# a = int(input('Enter the first term : '))
# d = int(input('Enter the common difference : '))
# running = True
# while running:
#     n = int(input('Enter the desired term : '))
#     nth_term = a + ((n-1) * d)
#     print(f"Desired Term = {nth_term}")
#
#     i = input('\nDo you want to calculate more (yes/no) ? ')
#     if i.lower() != 'yes':
#         running = False
#     else:
#         continue

# string = '123454321'
# list = [i for i in string]
# list2 = list.copy()
# list2.reverse()
# if list == list2:
#     print('Your String is Palindrome!')
# else:
#     print('Sorry, your string is not a palindrome!')

# name = input('Enter your name : ')
# father_name = input("Enter your father's name : ")
# roll_no = int(input('Enter your roll number : '))
# subjects = {}
# total_marks = 500
# obtained_marks = 0
# for i in range(5):
#     subject = input('Enter subject : ')
#     mark = float(input(f'Enter marks of {subject.title()} : '))
#     obtained_marks += mark
#     subjects.update({subject : mark})
# percentage = (obtained_marks/total_marks) * 100
# if percentage >= 85:
#     grade = 'A+'
# elif percentage >= 75:
#     grade = 'A'
# elif percentage >= 65:
#     grade = 'B'
# elif percentage >= 55:
#     grade = 'C'
# else:
#     grade = 'Fail'
# print("\t\t-------Result-------")
# print(f"Name = {name.title()}"
#       f"\nFather's Name = {father_name.title()}"
#       f"\nRoll # = {roll_no}")
# for i, j in subjects.items():
#     print(i.title(), '=', j)
# print(f"Obtained Marks = {obtained_marks} out of {total_marks}"
#       f"\nPercentage = {percentage}"
#       f"\nGrade = {grade}")

# initial_value = int(input('Enter starting point : '))
# final_value = int(input('Enter Ending point : '))
# for i in range()
#
# i = int(input('Starting point : '))
# f = int(input('Ending point : '))
# for j in range(i, f+1):
#     for k in range(i, f+1):
#         print(j*k, end=" ")
#     print()

# def matrix_addition(matrix1, matrix2):
#     r = [[0 for col in range(len(matrix1))] for row in range(len(matrix1))]
#     for i in range(len(m1)):
#         for j in range(len(m2)):
#             r[i][j] = matrix1[i][j] + matrix2[i][j]
#     return r
# m1 = [[1, 2],
#       [3, 4]]
# m2 = [[4, 2],
#       [1, 2]]
# res = matrix_addition(m1, m2)
# for i in res:
#     print(i)

# def matrix_multiplication(m1, m2):
#     n = len(m1)
#     result = [[0 for i in range(n)] for j in range(n)]
#     for i in range(n):
#         for j in range(n):
#             for k in range(n):
#                 result[i][j] += m1[i][k] * m2[k][j]
#     return result
# A = [[1, 2],
#      [3, 4]]
# B = [[5, 6],
#      [7, 8]]
# result = matrix_multiplication(A, B)
# for i in result:
#     print(i)

# LAB 5
# n = int(input('Enter the value to execute the while loop : '))
# sum = 0
# i = 1
# while i <= n:
#     sum += i
#     i += 1
# print('Sum is', sum)

# i = 0
# f = 10
# while i < f:
#     print(i, 'is less than f')
#     i += 1
# else:
#     print(i, 'is not less than f')

# n = 100
# i = 1
# while i <= n:
#     if i % 2 != 0:
#         print(i, end=" ")
#     i += 1

# n = 14
# i = 1
# while i <= 4:
#     j = 1
#     while j <= n:
#         print('*', end="")
#         j += 1
#     i += 1
#     print()
#
# i = 1
# while i <= 4:
#     print(" " * 20, end="")
#     j = 1
#     while j <= n:
#         print('*', end="")
#         j += 1
#     i += 1
#     print()

# i = 1
# n = 8
# while i <= n:
#     j = 1
#     while j <= i:
#         print('*', end="")
#         j += 1
#     i += 1
#     print()


# i = 8
# while i >= 1:
#     j = 1
#     while j <= i :
#         print('*', end="")
#         j += 1
#     i -= 1
#     print()

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         fact = 1
#         i = 1
#         while i <= n:
#             fact *= i
#             i += 1
#     return fact
#
# i = 0
# while i <= 10:
#     print(f"The Factorial of {i} = {factorial(i)}")
#     i += 1


# LAB 6
# def cube():
#     l = []
#     for i in range(1, 31):
#         l.append(i**3)
#     print(l[:6])
#     print(l[-6:])
# cube()

# list = [2, 1, 3, 5, 4, 3, 8]
# list.insert(0, 9)
# list.extend([9, 8, 7])
# print(list)
# list.pop(4)
# print(list)
# list.sort()
# print(list)
# list.remove(1)
# print(list)
# del list
# print(list)

# from math import *
# for i in range(4):
#     length = int(input('\nEnter the length of the ladder in ft : '))
#     angle = int(input('Enter the angle in degree : '))
#     angle_rad = angle * (pi/180)
#     height = length * sin(angle_rad)
#     print(f"Height of the ladder is : {round(height)} ft")

# lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# middle_index = len(lst) // 2
# middle_element = lst[len(lst) // 2]
# lst.sort(reverse=True)
# lst.append(lst.pop(0))

# monthsL = ['Jan', 'Feb', 'Mar', 'May']
# monthsL.insert(3, 'Apr')
# monthsL.append('Jun')
# monthsL.pop()
# monthsL.pop(1)
# monthsL.reverse()
# monthsL.sort()
# print(monthsL)

# a, b = 6, 7
# c = (a+b)/2
# inventory = ['paper', 'staples', 'pencils']
# first, middle, last = 'John', 'Fitzgerald', 'Kennedy'
# fullname = first + ' ' + middle + ' ' + last

# LAB 7
# from math import *
# sample = [(2, 3), (4, 7), (8, 11), (3, 6)]
# n = 1
# for i in sample:
#     print(f"\nMinimum value of the element # {n} = {min(i)}")
#     print(f"Maximum value of the element # {n} = {max(i)}")
#     n += 1

# def check_hits(x, y):
#     radius = 10
#     return (x**2 + y**2) <= radius**2
# coordinates = [(0, 0), (10, 10), (6, 6), (7, 8)]
# for i, j in coordinates:
#     res = check_hits(i, j)
#     if res:
#         print(f"{res} - Dart at {(i, j)} hits the board!")
#     else:
#         print(f"{res} - Dart at {(i, j)} misses the board!")

# a = len('anachronistically') == len('counterintuitive') + 1
# print(a)
# b = 'misinterpretation' < 'misrepresentation'
# print(b)
# c = 'e' not in 'floccinaucinihilipilification'
# print(c)
# d = len('counterrevolution') == len('counter') + len('revolution')
# print(d)

# names = input('Enter provinces of Pakistan : ').split()
# provinces = tuple(names)
# print(provinces)

# LAB 8
# str = 'bilal nasir'
# print(str.find('my'))
# print(str.count('Hello'))
# print(str.replace('Hello', 'Hi'))
# print(str.capitalize())
# print(str.title())
# print(str.split())
# print(str.strip())
# print('bilal', 'nasir', sep=';')

# import time
# print(time.gmtime())
# print(time.localtime())
# print(time.strftime('%A, %d-%B-%Y %I:%M:%S %p %Z', time.localtime()))

# sample_time = time.strptime('13-7-18 21:40', '%d-%m-%y %H:%M')
# print(time.strftime('%A, %B %d %Y', sample_time))
# print(time.strftime('%I:%M %p Central Daylight Time on %m/%d/%Y', sample_time))
# print(time.strftime('I will meet you on %a %B %d at %I:%M %p', sample_time))

# forecast = 'It will be a sunny day today'
# count = forecast.count('day')
# weather = forecast.find('sunny')
# change = forecast.replace('sunny', 'cloudy')
# print(count)
# print(weather)
# print(change)

# def even(n):
#     for i in range(2, n+1):
#         if i % 2 == 0 or i % 3 == 0:
#             print(i ,end=",")
# even(17)

# message = 'The secret of this message is that it is secret.'
# length = len(message)
# count = message.count('secret')
# censored = message.replace('secret', 'xxxxxx')
# print(length)
# print(count)
# print(censored)

# def month(n):
#     months = 'JanFebMarAprMayJunJulAugSepOctNovDec'
#     start = (n-1) * 3
#     return months[start:start+3]
# print(month(12))

# def cheer(team_name):
#     team_name_upper = ' '.join(team_name.upper())
#     team_name_title = team_name.title()
#     print(team_name_upper)
#     print(team_name_title)
# cheer('bilal')

# LAB 9
# s = {'a', 'b', 'c'}
# print(s)

# s = {1, 3, 5}
# s.add(7)
# print(s)
# s.remove(7)
# print(s)
# s.discard(3)
# print(s)
# print(s.pop())
# s.clear()
# print(s)

# best = set()
# for i in range(5):
#     name = input('\nEnter your best students : ')
#     best.add(name.title())
#     print(f"{name.title()} is added to the set!")
# print('\t\t-----Best Students-----')
# print(best)

# friends = {'bilal', 'usman', 'ahad', 'imran', 'wahaj'}
# print(f"---Initial List of Friends---")
# for i in range(2):
#     n = input('\nEnter the friend who left NED : ')
#     if n in friends:
#         friends.remove(n)
#         print(f"{n.title()} has been removed from the list!")
#     else:
#         print(f"{n.title()} is not in the list!")
# print("\n-----Updated Friends List----")
# print(friends)

# best_dishes = {'biryani', 'karahi', 'burger', 'pizza'}
# while best_dishes:
#     removed_dish = best_dishes.pop()
#     print(f"{removed_dish} has been removed!")
# print(f"Set is not empty i.e. {best_dishes}")



# FILE HANDLING
# f = open('sample.txt', 'r')
# data = f.read()
# print(data)

# d = f.read(6)
# print(d)
# f.close()

# l1 = f.readline()
# l2 = f.readline()
# print(l1)
# print(l2)
# f.close()

# d = f.read()
# print(d)
# l = f.readline()
# print(l)
# f.close()

# f = open('sample.txt', 'w')
# f.write('This is not the sample text file.'
#         '\nThere is no blank line.')
# f.close()

# f = open('sample.txt', 'a')
# f.write("\nMy name is Bilal.")
# f.close()

# f = open('sample.txt', 'r+')
# f.write('That')
# print(f.read())
# f.close()

# f = open('sample.txt', 'w+')
# f.write('I am studying BESE.')
# f.close()

# f = open('sample.txt', 'a+')
# f.write('\nMy name is Bilal.')
# f.close()

# f = open('sample.txt', 'r')
# for i in range(4):
#     f.seek(0)
#     print(f.read())
# f.close()

# import os
# os.remove('sample.txt')

# with open('Demo.txt', 'r') as f:
#     d = f.read()
#     print(d)

# with open('Demo.txt', 'w') as f:
#     f.write('Hello!')

# with open('Demo.txt', 'r') as f:
#     l = f.readlines()
#     for line in l:
#         words = line.split()
#         print(words)

# L15
# def stats(f):
#     with open(f, 'r') as file:
#         data = file.read()
#         vowels = 0
#         for i in data:
#             if i in 'AEIOUaeiou':
#                 vowels += 1
#         lines = data.count('\n') + 1
#         words = data.split()
#     print(f'No. of Characters = {len(data)}'
#           f'\nNo. of Words = {len(words)}'
#           f'\nNo. of Lines = {lines}'
#           f'\nNo. of vowels = {vowels}')
# stats("abc.txt")

# def duplicate(file):
#     with open(file, 'r') as f:
#         data = f.read()
#         words = data.split()
#         unique_words = set()
#         for word in words:
#             if word in unique_words:
#                 return True
#             unique_words.add(word)
#         return False
# print(duplicate("Demo.txt"))



# def abc(file):
#     with open(file, 'r') as f:
#         data = f.read()
#     modified_list = []
#     words = data.split()
#     for word in words:
#         if len(word) == 4:
#             modified_list.append('xxxx')
#         else:
#             modified_list.append(word)
#     modified_data = ' '.join(modified_list)
#     with open(file, 'w') as f:
#         f.write(modified_data)
# abc("Demo.txt")


# def grades(file):
#     with open(file, 'r') as f:
#         data = f.read()
#         words = data.split()
#         unique_grades = sorted(set(words))
#         for grade in unique_grades:
#             print(f"Students got {grade} {words.count(grade)}")
# grades('grades.txt')

# LAB 12
# cities = ['karachi', 'lahore', 'hyderabad', 'islamabad', 'quetta']
# shuffle(cities)
# print(cities)

# print(f"\t\t----Students applying for Scholarship----")
# s = ['bilal', 'usman', 'anas', 'wahaj', 'sohaib']
# print(s)
# new_list = []
# for i in s:
#     removed_item = s.pop()
#     new_list.append(removed_item)
#
#
# print('\t\t---Awarded Students-----')
# x = sample(new_list, 2)
# print(f"-{x[0]}"
#       f"\n-{x[1]}")

# import random
# dice1 = [1, 2, 3, 4, 5, 6]
# dice2 = [1, 2, 3, 4, 5, 6]
# def d1():
#     return random.choice(dice1)
# def d2():
#     return random.choice(dice2)
# p1_d1 = d1()
# p1_d2 = d2()
# p2_d1 = d1()
# p2_d2 = d2()
# p1_total = p1_d1 + p1_d2
# p2_total = p2_d1 + p2_d2
# print(f"Player 1 dice {p1_d1} & {p1_d2} (Total : {p1_total})")
# print(f"Player 2 dice {p2_d1} & {p2_d2} (Total : {p2_total})")
# if p1_total > p2_total:
#     print(f"Player 1 is winner!")
# elif p1_total < p2_total:
#     print(f"Player 2 is winner!")
# else:
#     print('Match tied!')

# r = 5
# for i in range(r, 0, -1):
#     for j in range(i):
#         print(' ', end=' ')
#     for k in range(r-(i-1)):
#         print('*', end=' ')
#     for l in range(r-i):
#         print('*', end=' ')
#     print()

# def fibonacci(n):
#     a, b = 0, 1
#     result = []
#     for i in range(n):
#         result.append(a)
#         a = b
#         b = a+b
#     return result
# answer = fibonacci(9)
# print(answer)



# l1 = [1, 2, 3, 4]
# l2 = [5, 6, 7, 8]
# print(l1+l2)
# print(4*l1)
# print(sum(l1))
# print(max(l2))
# print(min(l1))

# t1 = (1, 2, 3, 1)
# t2 = (4, 5, 6)
# print(t1 + t2)
# print(4 * t2)
# print(t1[::-1])

# print(t1.index(3))
# print(t2.count(4))

# s1 = {1 ,2, 4}
# s1.update((5, 6))
# print(s1)

# d = {'name' : 'bilal', 'age' : 19}
# print(list(d.keys()))
# print(list(d.values()))
# print(list(d.items()))
# d.pop('age')
# print(d)
# d.popitem()
# print(d)

# PASS BY VALUE
# def value(value):
#     value += 1
#     print(f"Inside = {value}")
# x = 5
# print(f"Outside = {x}")
# value(x)
# print(f"Outside = {x}")

# PASS BY REFERENCE
# def reference(l):
#     l.append('banana')
#     print(f"Inside = {l}")
# list = ['apple', 'mango']
# print(f"Outside = {list}")
# reference(list)
# print(f"Outside = {list}")

# RECURSION
# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         factorial = n * fact(n-1)
#         return factorial
# print(fact(5))

# x = lambda a: a+10
# print(x(4))

# l = [1, 2, 3]
# try:
#     print(l[2])
# except IndexError:
#     print('index error')
# finally:
#     print('finished')

# try :
#     t = input()
# except EOFError as e:
#     print(e)