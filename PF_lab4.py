# a = 500
# b = 400
# if a == 400:
#     print("The value of a is equal to 400 ")
# if a < b:
#     print("The value of a is less than b")
# if a > b:
#     print("The value of a is greater than b")
# if a != b:
#     print("The value of a is not equal to b.")
# if a <= b:
#     print("The value of a is less than or equal to b.")
# if a >= b:
#     print("The value of a is greater than or equal to b.")
from typing import final

# a = 10
# b = 5
# c = 20
# if b < a < c:
#     print("Both conditions are True")
#
# a = 105
# b = 50
# c = 200
# if a > b or a > c:
#     print("At least one of the condition is True")

# l_limit = int(input('Enter lower limit : '))
# u_limit = int(input('Enter upper limit : '))
# for i in range(l_limit, u_limit + 1):
#     for j in range(2, i+1):
#         if i == 2 :
#             n = f'Prime = {i}'
#         elif i % j == 0:
#             n = f'Composite = {i}'
#         break
#     print(n)

# l_limit = int(input("Enter lower limit range: "))
# u_limit = int(input("Enter upper limit range: "))
#
# print("Prime numbers between",l_limit,"and",u_limit,"are:")
# for number in range(l_limit,u_limit + 1):
#     if number > 1:
#         for i in range(2,number):
#             if number % i == 0:
#                 break
#             else:
#                 print(number)
#                 break

# Write a program which takes the initial and final values from the user then print the sum of all the number.
# initial_value = int(input('Enter the initial value : '))
# final_value = int(input('Enter the final value : '))
# sum = 0
# for i in range(initial_value, final_value+1):
#     sum += i
# print(f'The sum is {sum}.')

# Write a program which takes the number of rows and columns from the user and generate the values in form of list.

# row_no = int(input('Enter the number of rows : '))
# col_no = int(input('Enter the number of columns : '))
# multi_list = [[0 for col in range(col_no)] for row in range(row_no)]
# for row in range(row_no):
#     for col in range(col_no):
#         multi_list[row][col] = row * col
#
# print(multi_list)

# Write a program which will check the data type of given data in a loop
# data_list = [12, 4.5, 6+8j, True, 'Bilal', [34, 69], (5, 10), {'name':'john', 'age':19}]
# for i in data_list:
#     print(f"The data type of {i} is {type(i)}.")

# Write a program to generate the ASCII Chart from 0 to 256.
# print(f"\t\t----ASCII CHART----")
# for i in range(257):
#     print(i,'=',chr(i),end="\t")

# Write a program to convert digital number from 0 to 16
# into binary, octal and hexadecimal number system.
# for i in range(0, 17):
#     print(f"Binary = {bin(i)}, Octal = {oct(i)}, Hexadecimal = {hex(i)}")
#
 # PATTERN
# for i in range(1, 6):
#     for j in range(i):
#         print('*',end=" ")
#     print()
# for i in range(i-1, 0, -1):
#     for j in range(i):
#         print('*', end=" ")
#     print()

# VOWEL COUNT PROGRAM
# str = input('Enter your string : ')
# # vowel = 0
# # for i in str:
# #     if i in 'aeiou' or i in 'AEIOU':
# #         vowel += 1
# # print(f'Number of vowels = {vowel}.')
# # print(vowel)

# PROGRAMMING EXERCISE
# QUESTION 1
# import cmath
# a = int(input('enter a = '))
# b = int(input('enter b = '))
# c = int(input('enter c = '))
# if a == 0:
#     print('not possible!')
# else:
#     x1 = (-b + cmath.sqrt((b ** 2) - (4 * a * c))) / 2 * a
#     x2 = (-b - cmath.sqrt((b ** 2) - (4 * a * c))) / 2 * a
# print(f'x1 = {x1}'
#       f'\nx2 = {x2}')

# QUESTION 2
# a = int(input('Enter the first term : '))
# d = int(input('Enter the common difference : '))
# while True :
#     n = int(input('Enter the desired term : '))
#     nth_term = a + ((n-1) * d)
#     if n == 1:
#         print(f"{n}st term = {nth_term}")
#     elif n == 2:
#         print(f"{n}nd term = {nth_term}")
#     elif n == 3:
#         print(f"{n}rd term = {nth_term}")
#     else:
#         print(f"{n}th term = {nth_term}")
#     more = input('\nDo you want to calculate more? (yes/no) ')
#     if more.lower() != 'yes':
#         break
#     else:
#         continue

# QUESTION 3
# str = 'hello'
# list = [i for i in str]
# list2 = list.copy()
# list2.reverse()
# if list == list2:
#     print('Palindrome')
# else:
#     print('sorry!')

# QUESTION 4
# name = input('Enter your name : ')
# father_name = input("Enter your father's name : ")
# roll_no = int(input('Enter your roll number : '))
# details = {}
# for i in range(5):
#     subject = input('Enter subject : ')
#     marks = int(input(f'Enter marks of {subject.title()} : '))
#     details.update({subject : marks})
# print('\t\t-----Result-----')
# print(f"Name : {name.title()}"
#       f"\nFather's name : {father_name.title()}"
#       f"\nRoll # : {roll_no}")
# for subject , mark in details.items():
#     print(subject, '=', mark)

# QUESTION 5
# start = int(input('Starting range : '))
# end = int(input('Ending range : '))
# matrix = []
# for i in range(start, end+1):
#     row = []
#     for j in range(start, end+1):
#         row.append(i*j)
#     matrix.append(row)
# for row in matrix:
#     print(row)

# QUESTION 6
# m1 = [[5, 6], [2, 3]]
# m2 = [[1, 9], [0, 8]]
# result = [[0 for i in range(len(m1))] for j in range(len(m1))]
# for i in range(len(m1)):
#     for j in range(len(m1)):
#         result[i][j] = m1[i][j] + m2[i][j]
# for i in result:
#     print(i)

# QUESTION 7
def matrix_multiply(A, B):
    n = len(A)
    result = [[0 for _ in range(n)] for j in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += A[i][k] * B[k][j]
    return result
A = [[1, 2],
     [3, 4]]
B = [[5, 6],
     [7, 8]]
result = matrix_multiply(A, B)
for i in result:
    print(i)

