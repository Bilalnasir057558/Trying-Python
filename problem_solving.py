# AVERAGE OF N NUMBERS
# num = int(input("How many numbers ? "))
# sum = 0
# for i in range(num):
#     number = float(input("Enter number : "))
#     sum += number
# avg = sum/num
# print(f"Average of given {num} numbers is {avg}")
from idlelib.sidebar import LineNumbers


# SUM OF FIRST N POSITIVE INTEGERS
# n = int(input("Enter the number : "))
# sum = 0
# for i in range(1, n+1):
#     sum += i
# print(f"Sum of first {n} positive integers is {sum}")

# WITH FORMULA
# n = int(input("Enter number : "))
# sum = (n * (n + 1)) / 2
# print(f"Sum of first {n} positive integers is {sum}")

# HOW TO GET TIME OF A PYTHON PROGRAM'S EXECUTION
# import time
# n = 100000
# def myFunc():
#     starting_time = time.time()
#     s = 0
#     for i in range(1, n+1):
#         s += i
#     ending_time = time.time()
#     return s, ending_time - starting_time
#
# result, execution_time = myFunc()
# print(f"Result : {result}, Execution time : {execution_time:.10f} seconds")

# CURRENT USERNAME
# import getpass
# print(getpass.getuser())

# COUNT VOWELS IN A GIVEN STRING
# def count_vowel(str):
#     vowels = 'AEIOUaeiou'
#     vowel_count = 0
#     for char in str:
#         if char in vowels:
#             vowel_count += 1
#     return vowel_count
# str = input("Enter the string : ")
# print(f"Total Vowels in a given string = {count_vowel(str)}")

# REVERSING A STRING USING SLICING
# def reverse_str(string):
#     return string[::-1]
# str = input('Enter string to reverse : ')
# print(f"Reversed String : {reverse_str(str)}")

# REPLACES ALL OCCURRENCES OF 'a' WITH '@' IN A STRING
# def replace_a_with_at(string):
#     return string.replace('a', '@').replace('A', '@')
#
# str = input("Enter string : ")
# print(f"Modified String : {replace_a_with_at(str)}")

# EVEN NUMBERS FROM 1 TO 50
# for i in range(1, 51):
#     if i % 2 == 0:
#         print(i, end=" ")

# FACTORIAL OF A NUMBER USING WHILE LOOP
# def facto(number):
#     if number == 0:
#         return 1
#     else:
#         factorial = 1
#         i = 1
#         while i <= number:
#             factorial *= i
#             i += 1
#         return factorial
# n = int(input('Enter the number : '))
# print(f"The factorial of {n} is {facto(n)}")

# MULTIPLICATION TABLE USING NESTED LOOP
# def multiplication_table():
#     for i in range(1, 11):
#         for j in range(1, 11):
#             print(f"{i} * {j} = {i*j}")
#         print()
# multiplication_table()

# PROGRAM TO CHECK WHETHER NUMBER IS POSITIVE, NEGATIVE OR O
# def check_num(number):
#     if number == 0:
#         print(f"The given number '{number}' is zero.")
#     elif number > 0:
#         print(f"The given number '{number}' is positive.")
#     else:
#         print(f"The given number '{number}' is negative.")
# n = int(input("Enter the number : "))
# check_num(n)

# GRADE PRINTING PROGRAM BASED ON MARKS INPUT
# def check_grade(mark):
#     if mark < 0 or mark > 100:
#         print('Invalid marks!')
#     else:
#         if mark >= 90:
#             grade = 'A'
#         elif mark >= 80:
#             grade = 'B'
#         elif mark >= 70:
#             grade = 'C'
#         else:
#             grade = 'Fail'
#         print(f"Grade = {grade}")
# marks = float(input("Enter your marks : "))
# check_grade(marks)

# MAXIMUM AND MINIMUM NUMBERS IN A LIST
# def check_max_min(list):
#     largest = list[0]
#     smallest = list[0]
#     for num in list:
#         if num > largest:
#             largest = num
#         elif num < smallest:
#             smallest = num
#     return largest, smallest
# list = [1, 2, 3, 4, 5, 6, 7]
# maximum_num, minimum_num = check_max_min(list)
# print(f"Maximum number in the given list = {maximum_num}"
#       f"\nMinimum number in the given list = {minimum_num}")

# REMOVE DUPLICATE VALUES IN A LIST
# def remove_duplicates(list):
#     modified_list = []
#     for i in list:
#         if i not in modified_list:
#             modified_list.append(i)
#     return modified_list
# l = [5, 6, 2, 6, 3, 2, 1, 5]
# print(f"List after removing duplicate values : {remove_duplicates(l)}")

# SORTING A LIST WITHOUT SORT METHOD (descending order)
# this algorithm is called bubble sort
# def sort_list(list):
#     for i in range(len(list)):
#         for j in range(len(list)-1):
#             if list[j] < list[j+1]:
#                 temp = list[j]
#                 list[j] = list[j+1]
#                 list[j+1] = temp
#     return list
# l = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(f"Sorted List = {sort_list(l)}")

# INDEX OF AN ELEMENT IN A TUPLE
# def idx_element(tuple, element):
#     try:
#         return tuple.index(element)
#     except ValueError:
#         return 'Element not found in tuple'
#
# tup = (2, 4, 6, 8, 10)
# el = int(input('Enter the element : '))
# print(f"Index of {el} in the given tuple = {idx_element(tup, el)}")

# ADDING A NEW ELEMENT IN A TUPLE
# def tuple_modify(tup, el):
#     l = list(tup)
#     l.append(el)
#     return tuple(l)
#
# t = (1, 2, 3, 4, 6, 7)
# element = int(input('Enter the number to add : '))
# print(f"Modified Tuple = {tuple_modify(t, element)}")

# UNPACK TUPLE INTO VARIABLES AND PRINT EACH VARIABLE
# def unpack_tuple(tuple):
#     if len(tuple) == 3:
#         a = tuple[0]
#         b = tuple[1]
#         c = tuple[2]
#         print(f"a = {a}, b = {b}, c = {c}")
#     else:
#         print('There must be exactly 3 elements in the tuple.')
# tup = (4, 61, 82)
# unpack_tuple(tup)

# PF LABS
# STRING
# PROGRAM TO PRINT ACRONYMS OF A GIVEN PHRASE
# def print_acronym(phrase):
#     result = ""
#     l = phrase.split()
#     for i in l:
#         result += i[0].upper()
#     return result
# p = input('Enter any phrase : ')
# print(f"Acronym of the given phrase is {print_acronym(p)}.")

# PROGRAM TO COUNT CHARACTERS, WORDS AND VOWELS IN A GIVEN PHRASE
# def check_phrase(phrase):
#     total_char = 0
#     total_words = 0
#     total_vowels = 0
#     words = phrase.split() # for words
#     for i in words:
#         total_words += 1
#     for i in phrase: # for characters
#         total_char += 1
#     vowels = 'AEIOUaeiou'
#     for i in phrase: # for vowels
#         if i in vowels:
#             total_vowels += 1
#     return total_char, total_vowels, total_words
# p = input('Enter any phrase : ')
# char, vowel, word = check_phrase(p)
# print(f"Total Characters = {char}"
#       f"\nTotal Words = {word}"
#       f"\nTotal Vowels
#       = {vowel}")

# LISTS
# l = ['A', 'B', h'C', 'D', 'E', 'F']
# for i in l:
#     print(i, end=" ")
# print()
# for i in l[::-1]:
#     print(i, end=" ")
# print()

# for j in range(len(l)):
#     for i in range(j):
#         print(' ', end="")
#     print(l[j], end=" ")

# APPEND FRUITS STARTING ONLY WIHT 'a', 'e', or 'm'
# fruits = []
# for i in range(2):
#     n = input('Enter any fruit name : ')
#     if n[0] in ('e', 'm', 'a'):
#         fruits.append(n)
# print(fruits)

# MATRIX ADDITION
# l1 = [[1, 2, 4], [4, 4, 5], [7, 3 ,3]]
# l2 = [[3, 6, 3], [9, 4, 1], [3, 0, 0]]
# l3 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
# for i in range(len(l1)):
#     for j in range(len(l1[0])):
#         l3[i][j] = l1[i][j] + l2[i][j]
# for i in l3:
#     print(i)

# MATRIX MULTIPLICATION
# def matrix_multiply(A, B):
#     n = len(A)
#     result = [[0 for h in range(n)] for j in range(n)]
#     for i in range(n):
#         for j in range(n):
#             for k in range(n):
#                 result[i][j] += l1[i][k] * l2[k][j]
#     return result
# l1 = [[1, 2],
#       [3, 4]]
# l2 = [[5, 6],
#       [7, 8]]
# result = matrix_multiply(l1, l2)
# for i in result:
#     print(i)


# TUPLE
# t1 = (1, 2, 3, ('mango', 'apple', 'orange'), True, 5.6)
# t2 = (10, 20, 30)
# t3 = t1 + t2 # concatenation
# print(t3)
# t4 = (t1, t2) # nesting
# print(t4)
# t5 = t2 * 3 # repetition
# print(t5)
# l1 = list(t1) # modifying a tuple
# l1.insert(0, 0)
# l1. append('ali')
# print(tuple(l1))

# SETS
# s1 = set()
# s2 = set()
# for i in range(5):
#     n = int(input('Enter the number : '))
#     s1.add(n)
#     d = s1.pop()
#     s2.add(d)
# print(s1)
# print(s2)

# s3 = {1, 3, 5, 7, 9, 1, 3, 5, 7, 9}
# print(len(s3))

# s1 = {2, 4, 6}
# s2 = {1, 2, 3, 4}
# union = s1.union(s2)
# intersection = s1.intersection(s2)
# difference = s1 - s2
# difference1 = s2 - s1
# symm_difference = s1.symmetric_difference(s2)
# print(union)
# print(intersection)
# print(difference)
# print(difference1)
# print(symm_difference)

# DICTIONARY
# d1 = {
#     'name' : 'bilal',
#     'age' : 19,
#     'address' : 'karachi',
#     'phone #' : {37585235, 893752499},
#     'hobbies' : ['reading', 'adventure sports'],
#     'CGPA' : 3.3
# }
# for keys in d1.keys():
#     print(keys, end=" ")
# print()
# for values in d1.values():
#     print(values, end=" ")
# print()
# for key, values in d1.items():
#     print(f"{key} : {values}")
# print(f"My favorite hobby is {d1['hobbies'][1].title()}")
# d1['name'] = 'salman'
# d1['hobbies'].append('workout')
# d1['phone #'].add(747283199)
# d1['phone #'].pop()
# print(d1)

# family = {
#     'person' : {'name' : 'ali', 'relation' : 'son'},
#     'father' : {'name' : 'imran', 'profession' : 'engineer', 'salary' : 40000, 'employee' : 'ENGRO'},
#     'mother' : {'name' : 'sara', 'profession' : 'house wife'}
# }
# for i, j in family.items():
#     print(f"{i} : {j}")
# family['mother']['profession'] = 'doctor'
# print(family)
# del family['mother']['profession']
# print(family)
# family['mother'].update({'employee' : 'google'})
# print(family)

# RECURSION
# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * fact(n-1)
# for i in range(11):
#     print(f"The Factorial of {i} is {fact(i)}")

# PROGRAM TO COUNT GRADES OF STUDENTS
# a_count = 0
# b_count = 0
# c_count = 0
# d_count = 0
# f_count = 0
# for i in range(10):
#     marks = int(input('Enter marks : '))
#     if marks < 0 or marks > 100:
#         print('Invalid marks!')
#     else:
#         if marks >= 85:
#             grade = 'A'
#             a_count += 1
#         elif marks >= 75:
#             grade = 'B'
#             b_count += 1
#         elif marks >= 65:
#             grade = 'C'
#             c_count += 1
#         elif marks >= 55:
#             grade = 'D'
#             d_count += 1
#         else:
#             grade = 'Fail'
#             f_count += 1
#
# print(f"Total A grades = {a_count}"
#         f"\nTotal B grades = {b_count}"
#         f"\nTotal C grades = {c_count}"
#         f"\nTotal D grades = {d_count}"
#         f"\nTotal F grades = {f_count}")

# PATTERNS
# for i in range(1, 6):
#     for j in range(1, 6):
#         print(i, end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, 6):
#         print(j, end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, 6):
#         print(j**2, end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, 6):
#         print(i**2, end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, 6):

# for i in range(1, 6):
#     for j in range(i):
#         print('*', end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(1, 6):
#         if i == j:
#             print(2, end=" ")
#         elif j == 1:
#             print(1, end=" ")
#         elif j == 5:
#             print(3, end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# for i in range(1, 8):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()

# for i in range(7, 0, -1):
#     for j in range(1, i+1):
#         print(7, end=" ")
#     print()

# m = 0
# for i in range(7, 0, -1):
#     m += 1
#     for j in range(1, i+1):
#         print(m, end=" ")
#     print()

# for i in range(1, 8):
#     for j in range(1, i+1):
#         print(i, end=" ")
#     print()

# for i in range(7, 0, -1):
#     for j in range(1, i+1):
#         print(i, end=" ")
#     print()

# for i in range(5, 0, -1):
#     for j in range(1, i+1):
#         print('*', end=" ")
#     print()

# n = 5
# for i in range(n):
#     for j in range(n-i-1):
#         print(' ', end="")
#     for k in range(i+1):
#         print(chr(97 + i), end=" ")
#     print()

r = 7
for i in range(r, 0, -1):
    for spaces in range(r-i):
        print(" ", end=" ")
    for j in range(1, i+1):
        print('*', end=" ")
    for k in range(1, i):
        print('*', end=" ")
    print()
