# def is_leap(year):
#     if year % 4 == 0:
#         if year % 100 == 0:
#             if year % 400 == 0:
#                 return True
#             return False
#         return True
# year = int(input())
# print(is_leap(year))


# def split_and_join(line):
#     result = line.split(" ")
#     result = "-".join(result)
#     return result
#
# line = input()
# result = split_and_join(line)
# print(result)

# def wrap(string, max_width):
#     list = []
#     start = 0
#     end = max_width
#     for i in string:
#         list.append(string[start : end])
#         start += max_width
#         end += max_width
#         if start >= len(string):
#             break
#     return '\n'.join(list)
# string = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# max_width = 4
# result = wrap(string, max_width)
# print(result)
# def swap_case(s):
#     c = ""
#     for i in s:
#         if i.isupper():
#             c += i.lower()
#         elif i.islower():
#             c += i.upper()
#         else:
#             c += i
#     return c
# s = input()
# print(swap_case(s))

# a = 'b'
# print(a.islower())
# b = ""
#
# print(b.join(['a', 'c', 'x', 'r']))


# list = [1, 2, 3, 4, 3, 2, 1]
# for i in list:
#     if list.count(i) == 1:
#         print(i)

# l1 = [[1, 2, 3], [4, 4, 5], [2, 2, 2]]
# l2 = [[1, 2, 3], [5, 6, 7], [8, 9, 10]]
# l3 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
# for i in range(len(l1)):
#     for j in range(len(l1[i])):
#         l3[i][j] = l1[i][j] + l2[i][j]
# for k in l3:
#     print(k)

# matrix = [
#     [11, 2, 4],
#     [4, 5, 6],
#     [10, 8, -12]
# ]
# primary = 0
# secondary = 0
# for i in range(len(matrix)):
#     primary += matrix[i][i]
#     secondary += matrix[i][len(matrix)-i-1]
# print(abs(primary-secondary))

# n = int(input())
# n = set(map(int, input().split()))
# b = int(input())
# french = input().split()
# print(n)
# print(french)

# A = set(map(int, input().split()))
# N = int(input())
# for i in range(N):
#     n = set(map(int, input().split()))
# set_ = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# set1 = {1, 2, 3, 4, 5,7, 8, 9 ,10}
# if set_.issuperset(set1):
#     print(True)
# else:
#     print(False)

# n = list(map(int, input().split()))
# arr = list(map(int, input().split()))
# a = set(map(int, input().split()))
# b = set(map(int, input().split()))
# happiness = 0
# for i in arr:
#     if i in a:
#         happiness += 1
#     elif i in b:
#         happiness -= 1
# print(happiness)

# s = 'AABCAAADA'
# k = 3
# start = 0
# end = k
# while end <= len(s):
#     sub_string = s[start:end]
#     start += k
#     end += k
#     result = ""
#     for char in sub_string:
#         if char not in result:
#             result += char
#     print(result)


# from collections import Counter
#
# x = int(input())
# z = map(int,input().split())
# z_dict = Counter(z)
# c = int(input())
# earning = 0
# for i in range(c):
#     size, price = map(int, input().split())
#     if z_dict[size]:
#         earning += price
#         z_dict[size] -= 1
# print(earning)

# PF PROBLEM 
# list = ['A', 'B', 'C', 'D', 'E', 'F']
# for k in list:
#     print(k,end=" ")
# for z in list[::-1]:
#     print(z, end=" ")
# print()
# for i in range(1, 6):
#     for j in range(i):
#         print(" ", end=" ")
#     print(list[i], end=" ")
#     print()

# import calendar
# from datetime import datetime
# month, day, year = map(int, input().split())
# date = datetime(year, month, day)
# day = (calendar.day_name[date.weekday()].upper())
# print(day)

# arr = [5, 3, 2, 4, 1]
# arr.sort()
# min_sum = sum(arr[:4])
# max_sum = sum(arr[1:])
# print(min_sum, max_sum)

# x1, v1, x2, v2 = map(int, input().split())
# if x2 > x1 and v2 > v1:
#     print("NO")
# else:
#     if (x2 - x1) % (v1 - v2) == 0 and v1 > v2:
#         print("YES")
#     else:
#         print("NO")