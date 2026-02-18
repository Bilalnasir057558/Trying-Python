# class_strength = int(input("Enter Class Strength : "))
# a = 0
# b = 0
# c = 0
# d = 0
# f = 0
# sum = 0
# for i in range(class_strength):
#     marks = int(input(f"Enter marks of student {i+1} : "))
#     sum += marks
#     while marks > 100 or marks < 0:
#         print(f"Invalid marks! Please try again!")
#         marks = int(input(f"Enter marks of student {i + 1} : "))
#     if 85 <= marks <= 100:
#         a += 1
#     elif marks >= 75:
#         b += 1
#     elif marks >= 65:
#         c += 1
#     elif marks >= 55:
#         d += 1
#     else:
#         f += 1
# average = sum / class_strength
# print(f"\tOverall Class Performance")
# print(f"A : {a}")
# print(f"B : {b}")
# print(f"C : {c}")
# print(f"D : {d}")
# print(f"F : {f}")
# print(f"Average Marks = {average}")

# Arithmetic Operator
# a = 22
# b = 10
#
# # Using sum operator
# print ("Sum is:", a+b)
# # Using subtract operator
# print ("Difference is:", a-b)
# # Using multiplication operator
# print ("Product is:", a*b)
# # Using division operator
# print ("Division is:", a/b)
# # Using integer division operator
# print ("Integer Division is:", a//b) # Using power operator
# print ("Raised to the Power is:", a**b) # Using modulo operator
# print ("Remainder is:", a%b)

# Assignment Operator
# x = 5
# x += 3
# print(x)
#
# x = 5
# x -= 3
# print(x)
#
# x = 5
# x *= 3
# print(x)
#
# x = 5
# x /= 3
# print(x)
#
# x = 5
# x%=3
# print(x)
#
# x = 5
# x//=3
# print(x)
#
# x = 5
# x **= 3
# print(x)
#
# x = 2  # And operator
# x &= 3
# print(x)
#
# x = 2  # Or operator
# x |= 3
# print(x)
#
# x = 2  # XOR operator ( returns 1 if and only if any one value is 1)
# x ^= 3
# print(x)
#

# x = 2
# x >>= 3
# print(x)
#
# x = 2
# x <<= 3
# print(x)

# Comparison Operator / Relational Operator
# x = 20
# y = 15
#
# print("X is equal to Y:", x == y)
# print("X is not equal to Y:", x != y)
# print("X is Greater than Y:",x > y)
# print("X is Less than Y:",x < y)
# print("X is Greater than or equal to Y:",x >= y)
# print("X is Less than or equal to Y:",x <= y)

# Logical Operator
# x = 15
# print(x > 13 and x < 20)
#
# x = 25
# print(x > 23 or x < 24)
#
# x = 35
# print(not(x > 33 and x < 40))

# Identity Operator
# IS operator
# x = ['ahmed', 'bashir']
# y = ['ahmed', 'bashir']
# z = x
# print(x is z)
# print(x is y)
# print(x == y)

# Is not operator
# x = ['ahmed', 'bashir']
# y = ['ahmed', 'bashir']
# z = x
# print(x is not z)
# print(x is not y)
# print(x == y)

# Membership Operator
# x = ['bilal', 'usman', 'wahaj']
# print('bilal' in x)
# print('hamza' not in x)

# PF LAB 3
# Programming Exercise
# Question 1
# r1= 0.5
# r2 = 1
# r3 = 2
# w = 10
# v1 = r1 * w
# v2 = r2 * w
# v3 = r3 * w
# print(f"Linear velocity of a point located {r1}m from the center = {v1}m/s")
# print(f"Linear velocity of a point located {r2}m from the center = {v2}m/s")
# print(f"Linear velocity of a point located {r3}m from the center = {v3}m/s")

# Question 2
# from math import *
# w = 5000
# r1 = 5
# r2 = 10
# w1 = 5000/60
# w_r = w1 * 2*pi
# print(f"Linear velocity of a point located {r1}cm from the center = {(w_r * r1).__ceil__()}cm/s")
# print(f"Linear velocity of a point located {r2}cm from the center = {(w_r * r2).__ceil__()}cm/s")

# Question 3
# radius = 30
# l_speed = 10
# radius_m = radius/100
# print(f"Angular velocity = {(l_speed/radius_m).__round__()}rad./s")

# Question 4
# d = 50
# s = 10
# t = 1
# r_s = d/2
# r_m = r_s/100
# v = s/t
# print(f"Angular Speed = {v/r_m}rad./s")

# Question 5
# from math import *
# r_s = 20
# r_m = 20/100
# w1 = 120
# w2 = w1/60
# w = w2 * 2*pi
# t = 10
# v = r_m * w
# s = v * t
# print(f"Distance = {s.__round__()}m")

# Question 6
# u = 50
# a = 10
# t = 2
# v = u +(a*t)
# s = (v**2 - u**2)/ (2*a)
# print(f"Distance = {s} miles")
# print(f"Distance = {s*1609.34}m")

# Question 7
# from math import *
# h = 100
# g = 32
# u = 0
# v = sqrt((2*g*h) + u**2)
# print(f"The stone will hit with a speed of {v} ft/s.")
# print(f"The stone will hit with a speed of {v*0.3048} m/s.")



