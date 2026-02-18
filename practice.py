# for i in range(1, 9):
#     for j in range(1, 9):
#         if i == j:
#             print(2, end=" ")
#         elif j == 1:
#             print(1, end=" ")
#         elif j == 8:
#             print(3, end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# def add_one(num):
#     num += 1
#     return num
# x = 5
# result = add_one(x) # x is passed by value
# print(x) # output = 5
# print(result) # output = 6
#
# def append_value(list_):
#     list_.append(4)
# new = [1, 2, 3]
# append_value(new) # new is passed by reference
# print(new)
# names = []
# for i in range(5):
#     name = input()
#     names.append(name)
# print(names)
# for name in names:
#     if name[0] in 'ABCDEFGHIJKLM':
#         print(name)
#     else:
#         continue

# def vowel_check(p):
#     i = 0
#     print('----VOWELS----')
#     for v in p:
#         if v in 'AEIOUaeiou':
#             print(f"vowel {v} found at location {i}")
#             i += 1
#         else:
#             i+=1
#             continue
#     print('----TOTAL WORDS----')
#     word = 1
#     for s in p:
#         if s == " ":
#             word+=1
#         else:
#             continue
#     print('Total words = ', word)
#     print('----CHARACTERS----')
#     print(len(p))
# phrase = input()
# vowel_check(phrase)

# a = 10
# b = 6
# print(a & b)
# print(a | b)
# print(~a)
# print(a ^ b)

# n = int(input())
# fact = 1
# for i in range(n, 1, -1):
#     fact *= i
# print(f'factorial = {fact}')
#
# n = int(input())
# fact = 1
# for i in range(2, n+1):
#     fact *= i
# print(f'factorial = {fact}')

# def sum(x, y):
#     print('sum = ', x + y)
# sum(3, 4)

# def fact(n):
#     f = 1
#     if n == 1 or n == 0:
#         return 1
#     else:
#         for i in range(2, n+1):
#             f *= i
#         return f
# x = int(input())
# result = fact(x)
# print(result)

# l = [60, 3, 10, 70, 88, 7]
# print(l)
# for i in range(len(l)):
#     for j in range(len(l)-1):
#         if l[j]>l[j+1]:
#             temp = l[j]
#             l[j] = l[j+1]
#             l[j+1] = temp
#             print(l)
#         else:
#             continue
# print(l)

# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * fact(n - 1)
#
#
# print(fact(5))

# r = [x**2 for x in range(1, 10)]
# print(r)
# l = [x for x in r if x>0]
# print(l)

# string = 'ABCDCDC'
# sub_string = 'CDC'
# start = 0
# len_sub_str = len(sub_string)
# count = 0
# for i in range(len(string)):
#     if sub_string == string[start : len_sub_str]:
#         count += 1
#     start += 1
#     len_sub_str += 1
# print(count)

# for i in range(1, 6):
#     for j in range(1, 6):
#         print(i*j, end=" ")
#     print()

# str = 'my name is bilal'
# list = str.split()
# print(list)
# dtr2 = ' '.join(list)
# print(dtr2)

# print(isinstance(1+2j, complex))
# print(isinstance(26.6, float))

# name = 'bilal'
# print(name.title())
# print(name.upper())
# print(name.lower())
