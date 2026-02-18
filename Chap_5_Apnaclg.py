# Loops in Python
# While Loop

# i = 1 #initialization
# while i <= 5: #stopping condition
#     print("Hello World")
#     i += 1 #increment
# print(i)

# i = 1
# while i <= 100:
#     print("Bilal", i)
#     i += 1

# Print numbers from 1 to 5
# i = 1
# while i <= 5:
#     print(i)
#     i += 1
# print("Loop Ended!")

# Print numbers from 5 to 1
# i = 5
# while i >= 1:
#     print(i)
#     i -= 1
# print("Loop Ended!")

# EXERCISE
# QUESTION 1
# PRINT NUMBERS FROM 1 TO 10
# i = 1
# while i <= 100:
#     print(i)
#     i += 1

# QUESTION 2
# PRINT NUMBERS FROM 100 TO 1
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1

# QUESTION 3
# PRINT THE MULTIPLICATION TABLE OF THE NUMBER N
# n = int(input("Enter the number for multiplication table : "))
# i = 1
# while i <= 10:
#     print(f"{n} * {i} = {n*i}")
#     i += 1

# QUESTION 4
# PRINT THE ELEMENTS OF FOLLOWING LIST USING A LOOP.
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# n = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 0 # Here i denotes index
# while i < len(n):
#     print(f"{n[i]}")
#     i += 1

# QUESTION 5
# SEARCH FOR A NUMBER X IN THIS TUPLE USING LOOP.
# (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# t = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# i = 0
# x = int(input("Enter the number to search : "))
# if x in t:
#     while i < len(t):
#         if x == t[i]:
#             print(f"Found at index {i}")
#         i += 1
# else:
#     print("Number is not present!")

# Break and Continue Keywords
# i = 1
# while i <= 5:
#     print(i)
#     if i == 3:
#         break
#     i += 1
# print("Loop Ended.")

# Searching number in a tuple
# t = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# x = int(input("Enter the number you want to find : "))
# i = 0
# active = True
# while active:
#     if x not in t:
#         print("Number is not present.")
#         more_find = input("\nDo you want to find another number(yes/no) : ")
#         if more_find == "no":
#             print('Program Finished!')
#             break
#         else:
#             x = int(input("\nEnter the number you want to find : "))
#     else:
#         while i < len(t):
#             if t[i] == x:
#                 print(f"{x} found at index {i}.")
#                 active = False
#                 break
#             else:
#                 print("Founding...")
#             i += 1

# Program to skip 3 while printing 0 to 5
# i = 0
# while i <= 5:
#     if i == 3:
#         i += 1
#         continue
#     print(i)
#     i += 1

# Program to print numbers from 1 to 10 but skip even numbers
# i = 1
# while i <= 10:
#     if i % 2 == 0:
#         i += 1
#         continue
#     print(i)
#     i += 1

# For Loop
# l = [1, 3, 4, 5, 6, 7, 8]
# for val in l:
#     print(val)
# t = (2, 4, 6, 8, 10)
# for values in t:
#     print(values)
# str = "apnacollege"
# for v in str:
#     print(v)

# For Loop with Else
# string = "Bilal"
# for name in string:
#     print(name)
# else:
#     print("Loop Ended!")

# EXERCISE
# QUESTION 1
# PRINT THE ELEMENTS OF LIST USING FOR LOOP
# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# for val in num:
#     print(val)

# QUESTION 2
# SEARCH FOR A NUMBER X IN THIS TUPLE USING FOR LOOP
# tup = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# x = int(input("Enter the number you want to find : "))
# idx = 0
# active = True
# while active:
#     if x not in tup:
#         print("Number is not present!")
#         more_input = input("\nDo you want to find another number(yes/no) : ")
#         if more_input != 'no':
#             x = int(input("Enter the number you want to find : "))
#         else:
#             print("Program Finished!")
#             active = False
#     else:
#         for num in tup:
#             if num == x:
#                 print(f"{x} found at index {idx}")
#             idx += 1
#             active = False

# Range Function
# print(range(5))
# seq = range(5)
# print(seq[0])
# print(seq[4])

# for i in range(5):
#     print(i)
# for i in range(2, 10):
#     print(i)
# for i in range(2, 10, 2):
#     print(i)

# PRINT EVEN NUMBERS FROM 1 TO 100
# for i in range(2, 101, 2):
#     print(i)

# PRINT ODD NUMBERS FROM 1 TO 99
# for i in range(1, 100, 2):
#     print(i)

# PRACTICE
# PRINT NUMBERS FROM 1 TO 100
# for i in range(1, 101):
#     print(i)

# PRINT NUMBERS FROM 100 TO 1
# for i in range(100, 0, -1):
#     print(i)

# PRINT THE MULTIPLICATION TABLE OF NUMBER N
# n = int(input("Enter the number : "))
# for i in range(1, 11):
#     print(f"{n} * {i} = {n*i}")

# PASS STATEMENT
# for i in range(5):
#     pass
# print("Some Work")

# i = 0
# if i > 5:
#     pass
# print('done')

# PRACTICE
# WAP TO FIND THE SUM OF FIRST N NATURAL NUMBERS(USING BOTH LOOPS)

# USING FOR LOOP
# n = int(input("Enter the number : "))
# sum = 0
# for i in range(1, n + 1):
#     sum += i
# print(f"The sum of numbers is {sum}")

# USING WHILE LOOP
# n = int(input("Enter the number : "))
# i = 1
# sum = 0
# while i <= n:
#     sum += i
#     i += 1
# print(f"The sum of numbers is {sum}.")

# WAP TO FIND THE FACTORIAL OF FIRST N NATURAL NUMBERS(USING BOTH FOR AND WHILE LOOP)
# USING FOR LOOP
# n = int(input("Enter the number : "))
# fact = 1
# for i in range(1, n+1):
#     fact *= i
# print(f"The factorial of {n} is {fact}.")

# USING WHILE LOOP
# n = int(input("Enter the number : "))
# i = 1
# fact = 1
# while i <= n:
#     fact *= i
#     i += 1
# print(f"The factorial of {n} is {fact}.")